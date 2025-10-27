# dalle.py


import os
from dotenv import load_dotenv
load_dotenv()
import openai
import requests

# Function to generate an image representing the customer complaint



def generate_image(prompt):
    """
    Generates an image based on a prompt using Azure OpenAI DALL-E endpoint (via HTTP request).
    Args:
        prompt (str): The prompt describing the issue.
    Returns:
        str: The path to the generated image.
    """
    api_key = os.getenv("AZURE_OPENAI_API_KEY")
    endpoint = os.getenv("AZURE_OPENAI_ENDPOINT")
    deployment_id = os.getenv("AZURE_OPENAI_DALLE_DEPLOYMENT", "dall-e-3")

    url = f"{endpoint}/openai/deployments/{deployment_id}/images/generations?api-version=2024-02-01"
    headers = {
        "api-key": api_key,
        "Content-Type": "application/json"
    }
    data = {
        "prompt": f'Create an image based on this message {prompt} in a studio setting.',
        "n": 1,
        "size": "1024x1024"
    }
    response = requests.post(url, headers=headers, json=data)
    if response.status_code != 200:
        raise RuntimeError(f"DALL-E API call failed: {response.status_code} {response.text}")

    result = response.json()
    image_url = result["data"][0]["url"]
    output_folder = os.path.join(os.path.dirname(__file__), "output")
    os.makedirs(output_folder, exist_ok=True)
    image_path = os.path.join(output_folder, "generated_image.png")
    img_data = requests.get(image_url).content
    with open(image_path, "wb") as handler:
        handler.write(img_data)
    return image_path

# Example Usage (for testing purposes, remove/comment when deploying):
# if __name__ == "__main__":
#     image_path = generate_image()
#     print(f"Generated image saved at: {image_path}")
