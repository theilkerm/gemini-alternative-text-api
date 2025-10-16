import os
import io
from typing import Optional
from fastapi import FastAPI, HTTPException, Depends, UploadFile, File, Form, Header
from fastapi.responses import JSONResponse
from dotenv import load_dotenv
import google.generativeai as genai
from PIL import Image

# Load environment variables from .env file
load_dotenv()

# Application-level configurations
ALLOWED_IMAGE_TYPES = {"image/jpeg", "image/png", "image/webp"}
MAX_IMAGE_SIZE_MB = 5

# Initialize FastAPI app
app = FastAPI(
    title="Gemini Alt Text Generation API",
    description="Internal API for generating accessible alternative text for images using Google Gemini Vision",
    version="1.0.0"
)

# Load secrets from environment
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
INTERNAL_API_SECRET_KEY = os.getenv("INTERNAL_API_SECRET_KEY")

# Validate that required environment variables are set
if not GEMINI_API_KEY:
    raise ValueError("GEMINI_API_KEY environment variable is not set")
if not INTERNAL_API_SECRET_KEY:
    raise ValueError("INTERNAL_API_SECRET_KEY environment variable is not set")

# Configure Google Gemini API
genai.configure(api_key=GEMINI_API_KEY)


async def verify_api_key(x_api_key: Optional[str] = Header(None)):
    """
    Dependency function to verify the API key from the request header.
    
    Args:
        x_api_key: The API key from the X-API-KEY header
        
    Raises:
        HTTPException: 403 Forbidden if the API key is missing or invalid
    """
    if not x_api_key:
        raise HTTPException(
            status_code=403,
            detail="API key is required. Please provide X-API-KEY header."
        )
    
    if x_api_key != INTERNAL_API_SECRET_KEY:
        raise HTTPException(
            status_code=403,
            detail="Invalid API key. Access forbidden."
        )
    
    return x_api_key


@app.post("/generate-alt-text")
async def generate_alt_text(
    image_file: UploadFile = File(...),
    language: str = Form(...),
    api_key: str = Depends(verify_api_key)
):
    """
    Generate alternative text for an uploaded image in the specified language.
    
    Args:
        image_file: The image file to generate alt text for
        language: The target language code (e.g., "English", "Turkish", "Spanish")
        api_key: API key validation dependency
        
    Returns:
        JSON response with the generated alt text
        
    Raises:
        HTTPException: 400 Bad Request for validation errors
        HTTPException: 500 Internal Server Error for generation failures
    """
    
    # Validation 1: Check content type
    if image_file.content_type not in ALLOWED_IMAGE_TYPES:
        raise HTTPException(
            status_code=400,
            detail=f"Invalid image type. Allowed types: {', '.join(ALLOWED_IMAGE_TYPES)}"
        )
    
    # Read the image file
    image_bytes = await image_file.read()
    
    # Validation 2: Check file size
    image_size_mb = len(image_bytes) / (1024 * 1024)
    if image_size_mb > MAX_IMAGE_SIZE_MB:
        raise HTTPException(
            status_code=400,
            detail=f"Image size exceeds maximum limit of {MAX_IMAGE_SIZE_MB}MB. Current size: {image_size_mb:.2f}MB"
        )
    
    try:
        # Load image using PIL
        image = Image.open(io.BytesIO(image_bytes))
        
        # Initialize the Gemini model (using gemini-2.5-flash for vision tasks)
        model = genai.GenerativeModel('gemini-2.5-flash')
        
        # Construct the prompt for generating alt text
        prompt = f"""You are an expert in web accessibility and image description. 
Generate a concise, descriptive alternative text (alt text) for the provided image.
The alt text should be clear, informative, and help visually impaired users understand the image content.
Keep it brief but descriptive, typically under 125 characters unless more detail is essential.
Provide the alt text in {language}.
Do not include phrases like "image of" or "picture of" - just describe what's in the image directly."""
        
        # Generate alt text using Gemini
        response = model.generate_content([prompt, image])
        
        # Extract the generated text
        if not response.text:
            raise HTTPException(
                status_code=500,
                detail="Failed to generate alt text. The model returned an empty response."
            )
        
        alt_text = response.text.strip()
        
        return JSONResponse(
            status_code=200,
            content={"alt_text": alt_text}
        )
        
    except HTTPException:
        # Re-raise HTTP exceptions
        raise
    except Exception as e:
        # Handle any other exceptions from Gemini API or image processing
        raise HTTPException(
            status_code=500,
            detail=f"An error occurred while generating alt text: {str(e)}"
        )


@app.get("/")
async def root():
    """Root endpoint providing API information."""
    return {
        "name": "Gemini Alt Text Generation API",
        "version": "1.0.0",
        "status": "active",
        "endpoint": "/generate-alt-text"
    }


@app.get("/health")
async def health_check():
    """Health check endpoint."""
    return {"status": "healthy"}

