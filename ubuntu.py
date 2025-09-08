import os
import requests
from urllib.parse import urlparse
import uuid

def fetch_image():
    # Prompt the user for an image URL
    url = input("🌍 Please enter the image URL: ").strip()
    
    # Create directory for fetched images
    save_dir = "Fetched_Images"
    os.makedirs(save_dir, exist_ok=True)
    
    try:
        # Request the image from the web
        response = requests.get(url, stream=True, timeout=10)
        response.raise_for_status()  # Raise HTTPError if request failed
        
        # Extract filename from URL
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path)
        
        # If no valid filename, generate one
        if not filename or "." not in filename:
            filename = f"image_{uuid.uuid4().hex}.jpg"
        
        save_path = os.path.join(save_dir, filename)
        
        # Save the image in binary mode
        with open(save_path, "wb") as f:
            for chunk in response.iter_content(1024):
                f.write(chunk)
        
        print(f"✅ Image successfully fetched and saved as: {save_path}")
    
    except requests.exceptions.MissingSchema:
        print("⚠️ Invalid URL. Please include http:// or https://")
    except requests.exceptions.Timeout:
        print("⏳ The request timed out. Please try again later.")
    except requests.exceptions.HTTPError as e:
        print(f"❌ HTTP error occurred: {e}")
    except requests.exceptions.RequestException as e:
        print(f"⚠️ A network error occurred: {e}")
    except Exception as e:
        print(f"⚠️ Unexpected error: {e}")

if __name__ == "__main__":
    fetch_image()
