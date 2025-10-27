# whisper.py


import os
import requests
from dotenv import load_dotenv
load_dotenv()

def transcribe_audio(audio_path):
    """
    Transcribes an audio file into text using Azure OpenAI Whisper endpoint (via HTTP request).

    Args:
        audio_path (str): Path to the audio file (mp3 or wav).
    Returns:
        str: The transcribed text of the audio file.
    """
    api_key = os.getenv("AZURE_OPENAI_API_KEY")
    endpoint = os.getenv("AZURE_OPENAI_ENDPOINT")
    deployment_id = os.getenv("AZURE_OPENAI_WHISPER_DEPLOYMENT", "whisper-1")

    if not api_key or not endpoint:
        raise EnvironmentError("Missing Azure OpenAI API key or endpoint in environment variables.")

    url = f"{endpoint}/openai/deployments/{deployment_id}/audio/transcriptions?api-version=2023-09-01-preview"
    headers = {
        "api-key": api_key
    }
    with open(audio_path, "rb") as audio_file:
        files = {
            "file": (os.path.basename(audio_path), audio_file, "audio/mpeg" if audio_path.endswith(".mp3") else "audio/wav")
        }
        data = {
            "response_format": "text",
            "language": "en"
        }
        response = requests.post(url, headers=headers, files=files, data=data)
    if response.status_code == 200:
        return response.text
    else:
        raise RuntimeError(f"Whisper API call failed: {response.status_code} {response.text}")

def transcribe_first_audio_and_save():
    """
    Finds the first audio file in the audio folder, transcribes it, and saves the result to output/transcription.txt
    """
    audio_folder = os.path.join(os.path.dirname(__file__), "audio")
    output_folder = os.path.join(os.path.dirname(__file__), "output")
    # Find first mp3 or wav file
    for fname in os.listdir(audio_folder):
        if fname.lower().endswith(('.mp3', '.wav')):
            audio_path = os.path.join(audio_folder, fname)
            transcription = transcribe_audio(audio_path)
            os.makedirs(output_folder, exist_ok=True)
            with open(os.path.join(output_folder, "transcription.txt"), "w") as f:
                f.write(transcription)
            print(f"Transcription saved to {os.path.join(output_folder, 'transcription.txt')}")
            return
    print("No audio file found in audio folder.")


# Example Usage:
if __name__ == "__main__":
    transcribe_first_audio_and_save()
