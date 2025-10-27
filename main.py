# main.py

# Import functions from other modules
from whisper import transcribe_audio
from dalle import generate_image
from vision import describe_image
from gpt import classify_with_gpt

# Main function to orchestrate the workflow


def main():
    """
    Orchestrates the workflow for handling customer complaints.
    Steps:
    1. Transcribe the audio complaint.
    2. Create a prompt from the transcription.
    3. Generate an image representing the issue.
    4. Describe the generated image.
    5. Annotate the reported issue in the image.
    6. Classify the complaint into a category/subcategory pair.
    """
    import os

    # Step 1: Transcribe the audio complaint
    from whisper import transcribe_first_audio_and_save
    transcribe_first_audio_and_save()
    transcription_path = os.path.join(os.path.dirname(__file__), "output", "transcription.txt")
    with open(transcription_path, "r") as f:
        transcription = f.read().strip()
    print("Transcription:", transcription)

    # Step 2: Create a prompt from the transcription
    # For demo, use transcription directly as prompt
    prompt = transcription
    prompt_path = os.path.join(os.path.dirname(__file__), "output", "prompt.txt")
    with open(prompt_path, "w") as f:
        f.write(prompt)
    print("Prompt:", prompt)

    # Step 3: Generate an image representing the issue
    from dalle import generate_image
    image_path = generate_image(prompt)
    print("Generated image path:", image_path)

    # Step 4: Describe the generated image
    from vision import describe_image
    image_description = describe_image(image_path)
    image_description_path = os.path.join(os.path.dirname(__file__), "output", "image_description.txt")
    with open(image_description_path, "w") as f:
        f.write(image_description)
    print("Image Description:", image_description)

    # Step 5: Annotate the reported issue in the image
    # For demo, assume annotation is part of describe_image or skip if not implemented

    # Step 6: Classify the complaint into a category/subcategory pair
    from gpt import classify_with_gpt
    classification = classify_with_gpt(image_description)
    classification_path = os.path.join(os.path.dirname(__file__), "output", "classification.txt")
    with open(classification_path, "w") as f:
        f.write(classification)
    print("Classification:", classification)

    print("Workflow complete. All results saved in output folder.")


# Example Usage:
if __name__ == "__main__":
    main()
