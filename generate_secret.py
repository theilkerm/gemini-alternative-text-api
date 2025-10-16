"""
Script to generate a secure random secret key for the Internal API.
Run this script to generate a strong secret key for INTERNAL_API_SECRET_KEY.
"""

import secrets
import string

def generate_secret_key(length=32):
    """
    Generate a cryptographically secure random secret key.
    
    Args:
        length: Length of the secret key (default: 32)
        
    Returns:
        A URL-safe random string
    """
    # Using token_urlsafe is recommended for API keys as it's URL-safe
    return secrets.token_urlsafe(length)

def generate_hex_key(length=32):
    """
    Generate a hexadecimal secret key.
    
    Args:
        length: Number of bytes (default: 32, resulting in 64 hex characters)
        
    Returns:
        A hexadecimal random string
    """
    return secrets.token_hex(length)

def generate_alphanumeric_key(length=32):
    """
    Generate an alphanumeric secret key (letters and digits only).
    
    Args:
        length: Length of the secret key (default: 32)
        
    Returns:
        A random alphanumeric string
    """
    alphabet = string.ascii_letters + string.digits
    return ''.join(secrets.choice(alphabet) for _ in range(length))

if __name__ == "__main__":
    print("=" * 70)
    print("SECURE API SECRET KEY GENERATOR")
    print("=" * 70)
    print()
    
    print("Option 1: URL-Safe Token (Recommended)")
    print("-" * 70)
    url_safe_key = generate_secret_key(32)
    print(f"INTERNAL_API_SECRET_KEY=\"{url_safe_key}\"")
    print()
    
    print("Option 2: Hexadecimal Token")
    print("-" * 70)
    hex_key = generate_hex_key(32)
    print(f"INTERNAL_API_SECRET_KEY=\"{hex_key}\"")
    print()
    
    print("Option 3: Alphanumeric Token")
    print("-" * 70)
    alphanumeric_key = generate_alphanumeric_key(48)
    print(f"INTERNAL_API_SECRET_KEY=\"{alphanumeric_key}\"")
    print()
    
    print("=" * 70)
    print("INSTRUCTIONS:")
    print("1. Copy one of the keys above")
    print("2. Paste it into your .env file")
    print("3. Keep this key secure and never commit it to version control")
    print("=" * 70)

