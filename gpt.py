# gpt.py


import os
import json
import requests
from dotenv import load_dotenv
load_dotenv()

# Function to classify the customer complaint based on the image description



def classify_with_gpt(image_description):
    """Classify a complaint using Azure OpenAI chat/completions endpoint via HTTP.
    Args:
        image_description (str): Text describing the generated product image.
    Returns:
        str: Classification result (expected JSON or plain text).
    """
    api_key = os.getenv("AZURE_OPENAI_API_KEY")
    endpoint = os.getenv("AZURE_OPENAI_ENDPOINT")
    deployment_id = os.getenv("AZURE_OPENAI_GPT_DEPLOYMENT", "gpt-4")
    if not api_key or not endpoint:
        raise EnvironmentError("Missing Azure OpenAI API key or endpoint.")

    # Load categories from categories.json
    categories_path = os.path.join(os.path.dirname(__file__), "categories.json")
    with open(categories_path, "r") as f:
        categories = json.load(f)
    
    # Build category list for prompt
    category_list = ", ".join(categories.keys())
    
    url = f"{endpoint}/openai/deployments/{deployment_id}/chat/completions?api-version=2024-02-01"
    headers = {"api-key": api_key, "Content-Type": "application/json"}
    user_prompt = (
        f"Given the following product complaint description, classify it into one of these categories: {category_list}. "
        f"Also select the most appropriate subcategory from the category's list. "
        f"Categories and subcategories: {json.dumps(categories)}. "
        f"Return ONLY JSON like {{\"category\":\"...\",\"subcategory\":\"...\"}}. "
        f"Description: {image_description}"
    )
    payload = {
        "messages": [
            {"role": "system", "content": "You classify product complaints into predefined categories and subcategories based on the provided list."},
            {"role": "user", "content": user_prompt}
        ],
        "max_tokens": 150,
        "temperature": 0.1
    }
    resp = requests.post(url, headers=headers, json=payload)
    if resp.status_code != 200:
        raise RuntimeError(f"Classification failed: {resp.status_code} {resp.text}")
    data = resp.json()
    return data["choices"][0]["message"]["content"].strip()

# Example Usage (for testing purposes, remove/comment when deploying):
# if __name__ == "__main__":
#     classification = classify_with_gpt()
#     print(classification)
