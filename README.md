# Gemini Alt Text Generation API

A secure, internal-facing API that generates multilingual alternative text (alt text) for images using Google's Gemini Vision API. This service helps improve web accessibility by providing descriptive text for images on demand.

## Features

- 🔒 **Secure endpoint with API Key authentication** - Protected by custom header-based authentication
- 🌍 **Support for multiple languages** - Generate alt text in any language supported by Gemini
- ⚙️ **Configurable limits for image type and size** - Control accepted formats and maximum file sizes
- 🤖 **Powered by Google's Gemini 2.5 Flash model** - State-of-the-art AI for image understanding
- ⚡ **Fast and lightweight** - Built with FastAPI for high performance
- ♿ **Accessibility-focused** - Generates concise, descriptive alt text following best practices

## Setup and Installation

### 1. Clone the Repository

```bash
git clone (https://github.com/theilkerm/gemini-alternative-text-api)
cd gemini-alternative-text-api
```

### 2. Create and Activate a Python Virtual Environment

**On Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**On macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

## Configuration

### Generate API Secret Key

Before configuring your environment, you can generate a secure API secret key using the included script:

```bash
python generate_secret.py
```

This will output three different secure key options. Choose one and use it for your `INTERNAL_API_SECRET_KEY`.

### Environment Variables

This API requires a `.env` file to store sensitive configuration. Follow these steps:

1. **Copy the example file:**
   ```bash
   cp .env.example .env
   ```

2. **Edit the `.env` file** and configure the following variables:

   - **`GEMINI_API_KEY`**: Your Google Gemini API key
     - Obtain from: [Google AI Studio](https://makersuite.google.com/app/apikey)
     - Sign in with your Google account and create a new API key
   
   - **`INTERNAL_API_SECRET_KEY`**: A strong secret key for securing your API
     - Generate a secure random string (recommended: 32+ characters)
     - **Easy method:** Run the included generator script:
       ```bash
       python generate_secret.py
       ```
     - **Manual method:** Use Python directly:
       ```python
       import secrets
       print(secrets.token_urlsafe(32))
       ```

**Example `.env` file:**
```env
GEMINI_API_KEY="AIzaSyC_your_actual_gemini_key_here"
INTERNAL_API_SECRET_KEY="your-super-secret-random-key-here-32chars"
```

⚠️ **Important:** Never commit your `.env` file to version control. It should remain local and secure.

## Running the API

Start the development server with auto-reload:

```bash
uvicorn main:app --reload
```

The API will be available at: `http://127.0.0.1:8000`

For production deployment, remove the `--reload` flag and consider additional options:
```bash
uvicorn main:app --host 0.0.0.0 --port 8000 --workers 4
```

## API Usage

### Endpoint

**`POST /generate-alt-text`**

Generates alternative text for an uploaded image in the specified language.

### Authentication

All requests must include the following header:

```
X-API-KEY: your_strong_secret_key_here
```

### Request Parameters

**Content-Type:** `multipart/form-data`

| Parameter    | Type   | Required | Description                                      |
|-------------|--------|----------|--------------------------------------------------|
| `image_file` | File   | Yes      | The image file to analyze (JPEG, PNG, or WebP)  |
| `language`   | String | Yes      | Target language for alt text (e.g., "English", "Turkish", "Spanish") |

### Image Requirements

- **Allowed formats:** JPEG, PNG, WebP
- **Maximum size:** 5 MB
- **Recommended:** Clear, high-quality images for best results

### Example Request (cURL)

```bash
curl -X POST "http://127.0.0.1:8000/generate-alt-text" \
  -H "X-API-KEY: your_strong_secret_key_here" \
  -F "image_file=@/path/to/your/image.jpg" \
  -F "language=English"
```

### Example Request (Python)

```python
import requests

url = "http://127.0.0.1:8000/generate-alt-text"
headers = {"X-API-KEY": "your_strong_secret_key_here"}
files = {"image_file": open("image.jpg", "rb")}
data = {"language": "English"}

response = requests.post(url, headers=headers, files=files, data=data)
print(response.json())
```

### Example Request (JavaScript/Fetch)

```javascript
const formData = new FormData();
formData.append('image_file', fileInput.files[0]);
formData.append('language', 'English');

fetch('http://127.0.0.1:8000/generate-alt-text', {
  method: 'POST',
  headers: {
    'X-API-KEY': 'your_strong_secret_key_here'
  },
  body: formData
})
.then(response => response.json())
.then(data => console.log(data));
```

## Example Responses

### Success (200 OK)

```json
{
  "alt_text": "A golden retriever playing fetch in a sunny park with green grass and trees in the background"
}
```

### Authentication Error (403 Forbidden)

**Missing API Key:**
```json
{
  "detail": "API key is required. Please provide X-API-KEY header."
}
```

**Invalid API Key:**
```json
{
  "detail": "Invalid API key. Access forbidden."
}
```

### Validation Error (400 Bad Request)

**Invalid Image Type:**
```json
{
  "detail": "Invalid image type. Allowed types: image/jpeg, image/png, image/webp"
}
```

**Image Too Large:**
```json
{
  "detail": "Image size exceeds maximum limit of 5MB. Current size: 7.32MB"
}
```

### Server Error (500 Internal Server Error)

```json
{
  "detail": "An error occurred while generating alt text: [error details]"
}
```

## Additional Endpoints

### Health Check

**`GET /health`**

Check if the API is running:

```bash
curl http://127.0.0.1:8000/health
```

Response:
```json
{
  "status": "healthy"
}
```

### Root Information

**`GET /`**

Get API information:

```bash
curl http://127.0.0.1:8000/
```

Response:
```json
{
  "name": "Gemini Alt Text Generation API",
  "version": "1.0.0",
  "status": "active",
  "endpoint": "/generate-alt-text"
}
```

## Configuration Options

You can modify the following constants in `main.py` to customize the API behavior:

```python
# Allowed image MIME types
ALLOWED_IMAGE_TYPES = {"image/jpeg", "image/png", "image/webp"}

# Maximum image file size in megabytes
MAX_IMAGE_SIZE_MB = 5
```

## Best Practices

1. **Keep your API key secure** - Never expose your `INTERNAL_API_SECRET_KEY` publicly
2. **Use HTTPS in production** - Ensure all API communications are encrypted
3. **Monitor usage** - Track API calls to manage costs and performance
4. **Validate inputs** - The API validates image types and sizes, but always validate on the client side too
5. **Handle errors gracefully** - Implement proper error handling in your client applications
6. **Cache results** - Consider caching generated alt text to reduce API calls

## Troubleshooting

### "GEMINI_API_KEY environment variable is not set"
- Ensure your `.env` file exists and contains `GEMINI_API_KEY`
- Check that the `.env` file is in the same directory as `main.py`

### "Invalid API key. Access forbidden."
- Verify that the `X-API-KEY` header matches `INTERNAL_API_SECRET_KEY` in your `.env` file
- Check for extra spaces or special characters in your secret key

### "Model not found" or "404 error"
- Run the model listing script to check available models:
  ```bash
  python list_models.py
  ```
- Update `main.py` line 108 with the recommended model from the script output

### "Failed to generate alt text"
- Verify your Gemini API key is valid and active
- Check your Google Cloud quota and billing status
- Ensure the image is clear and not corrupted

## License

See LICENSE.md for details.

## Support

For issues, questions, or contributions, please contact the development team or open an issue in the repository.
