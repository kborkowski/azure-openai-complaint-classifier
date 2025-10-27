# vision.py


import os
import base64
import requests
from dotenv import load_dotenv
load_dotenv()

# Function to describe the generated image and annotate issues



def describe_image(image_path):
    """Describe the generated image using Azure OpenAI GPT-4 Vision via HTTP.
    Args:
        image_path (str): Path to the generated image file.
    Returns:
        str: Model generated description text.
    """
    api_key = os.getenv("AZURE_OPENAI_API_KEY")
    endpoint = os.getenv("AZURE_OPENAI_ENDPOINT")
    deployment_id = os.getenv("AZURE_OPENAI_GPT_DEPLOYMENT", "gpt-4")
    if not api_key or not endpoint:
        raise EnvironmentError("Missing Azure OpenAI API key or endpoint.")

    with open(image_path, "rb") as f:
        b64_img = base64.b64encode(f.read()).decode("utf-8")

    url = f"{endpoint}/openai/deployments/{deployment_id}/chat/completions?api-version=2024-02-01"
    headers = {"api-key": api_key, "Content-Type": "application/json"}
    payload = {
        "messages": [
            {"role": "system", "content": "You provide concise factual descriptions of product images for customer support."},
            {"role": "user", "content": [
                {"type": "text", "text": "Describe visible product issues (if any) in this road bike image."},
                {"type": "image_url", "image_url": {"url": f"data:image/png;base64,{b64_img}"}}
            ]}
        ],
        "max_tokens": 250,
        "temperature": 0.2
    }
    resp = requests.post(url, headers=headers, json=payload)
    if resp.status_code != 200:
        raise RuntimeError(f"Vision description failed: {resp.status_code} {resp.text}")
    data = resp.json()
    return data["choices"][0]["message"]["content"].strip()

# Example Usage (for testing purposes, remove/comment when deploying):
# if __name__ == "__main__":
#     description = describe_image()
#     print(description)
