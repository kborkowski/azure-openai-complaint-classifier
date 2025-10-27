To successfully develop and run this project, you'll need specific software, programming tools, and cloud resources. Below is an overview of the technical project environment:

1. Programming Language
Python 3.10+
2. Libraries and Dependencies
OpenAI: Used for accessing models such as Whisper, DALL-E, and GPT.
Requests: For handling HTTP requests, particularly for image downloads.
Pillow (PIL): For image processing and annotation.
JSON: For handling and parsing JSON responses.
3. Development Tools
Code Editor/IDE: Use the provided Visual Studio Code (VS Code) workspace on the following page, or use VS Code or Jupyter Notebook on your local machine (see instructions below)
Version Control: Git is recommended for version control to track changes and store your work.
4. Cloud Resources
See the next page for instructions for accessing the provided Azure account in the Udacity classroom.

Azure OpenAI Service:
Deployments for Whisper, DALL-E, and GPT models are necessary.
Obtain API keys and set up the endpoint URL in the Azure portal.
Azure Resource Group: Create a resource group in your Azure account for managing related resources (e.g., OpenAI services).
5. Environment Variables
Set up environment variables for secure access to Azure services:

AZURE_OPENAI_API_KEY: Your unique API key for the Azure OpenAI Service.
AZURE_OPENAI_ENDPOINT: The endpoint URL for connecting to the service.
Export these variables in your terminal:

export AZURE_OPENAI_API_KEY='your_api_key'
export AZURE_OPENAI_ENDPOINT='your_endpoint_url'
6. File Structure
Organize your project folder with the following structure:

customer-complaint-classification/
│
├── main.py              # Main orchestrator for the project workflow
├── whisper.py           # Module for audio transcription
├── dalle.py             # Module for image generation
├── vision.py            # Module for image description and annotation
├── gpt.py               # Module for complaint classification
├── categories.json      # File containing category and subcategory metadata
├── audio/               # Directory for input audio files
└── output/              # Directory for storing generated outputs
8. Data Formats
Input:
Audio files: Supported formats include MP3 and WAV for transcription.
Output:
Text files for transcription (transcription.txt).
PNG images for visual representations (generated_image.png, annotated_image.png).
Text files for image descriptions and classifications (image_description.txt, classification.txt).
9. Execution Workflow
The environment must support a sequential execution of tasks:

Run main.py to initiate the process.
Transcription via whisper.py processes audio files and returns text.
Prompt generation in main.py feeds into dalle.py for image creation.
Image analysis and annotation are performed in vision.py.
Classification is finalized in gpt.py based on text and image outputs.
Workspace Instructions
On the following page, a workspace is provided in the classroom for you to use.

Local Machine Instructions
If you prefer to run this project on your own local workstation, follow these step-by-step setup instructions to prepare your development environment:

1. System Requirements
Operating System: Windows, macOS, or Linux.
Processor: A modern multi-core processor (e.g., Intel i5 or higher).
RAM: Minimum of 8 GB (16 GB recommended for better performance).
Storage: At least 10 GB of free disk space for code, data, and dependencies.
Internet Connection: Required for accessing Azure services and API calls.
2. Install Python
Ensure Python 3.12 is installed on your system:

Download Python from the official Python website(opens in a new tab).
Verify Installation:
python --version
or

python3 --version
3. Set Up a Virtual Environment (Recommended)
Creating a virtual environment helps keep dependencies isolated:

Create Virtual Environment:
python -m venv env
Activate Virtual Environment:
Windows:
.\env\Scripts\activate
macOS/Linux:
source env/bin/activate
4. Install Required Python Libraries
Install the project dependencies using pip:

pip install openai requests pillow
Ensure that pip is updated to the latest version:

pip install --upgrade pip
5. Set Up Project Folder Structure
Create a folder for your project and organize it as follows:

customer-complaint-classification/
│
├── main.py              # Main orchestrator for the project workflow
├── whisper.py           # Module for audio transcription
├── dalle.py             # Module for image generation
├── vision.py            # Module for image description and annotation
├── gpt.py               # Module for complaint classification
├── categories.json      # File containing category and subcategory metadata
├── audio/               # Directory for input audio files
└── output/              # Directory for storing generated outputs
6. Set Environment Variables
Configure your system to securely store API keys:

Windows:
set AZURE_OPENAI_API_KEY=your_api_key
set AZURE_OPENAI_ENDPOINT=your_endpoint_url
macOS/Linux:
export AZURE_OPENAI_API_KEY='your_api_key'
export AZURE_OPENAI_ENDPOINT='your_endpoint_url'
You can also add these lines to your shell profile (e.g., .bashrc or .zshrc) for automatic loading.

7. Verify Installation and Configuration
Run the following script to ensure the environment is set up correctly:

import openai
import requests
from PIL import Image

print("Environment setup successful.")
8. Run the Project
Start executing the project with:

python main.py
9. Additional Tools (Optional)
Code Editor: Visual Studio Code (VS Code) with Python extensions for better development experience.
Version Control: Use Git for tracking changes and collaborating:
git init
10. Troubleshooting Tips
Common Errors:
If you encounter ModuleNotFoundError, ensure that your virtual environment is activated and pip install was executed within that environment.
For API-related issues, double-check that your AZURE_OPENAI_API_KEY and AZURE_OPENAI_ENDPOINT are correctly set.
Debugging:
Use print statements and Python's built-in logging module to debug issues.
Check intermediate outputs by reviewing files generated in the output/ directory.
By following these setup instructions, your local workstation will be ready for developing and running the "Customer Complaint Classification Solution" project.