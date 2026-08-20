"""
AI Content Generator
Generates stories, poems, or articles based on user-provided topics
using Google's Gemini API.
"""

from google import genai

# Load API key
API_KEY = "YOUR_API_KEY_HERE"  # Replace with your Gemini API key
client = genai.Client(api_key=API_KEY)


def generate_content(topic: str, content_type: str) -> str:
    """
    Generates content using the Gemini API.

    Args:
        topic: The subject to write about.
        content_type: Type of content (story, poem, or article).

    Returns:
        The generated text.
    """
    prompt = f"Write a short, creative {content_type} about: {topic}"
    response = client.models.generate_content(
        model="gemini-flash-latest",
        contents=prompt
    )
    return response.text


def main():
    print("=== AI Content Generator ===")
    print("This tool generates a story, poem, or article based on your topic\n")

    while True:
        topic = input("Enter a topic (or type 'exit' to quit): ")
        if topic.lower() == "exit":
            print("Thank you! Exiting the program.")
            break

        content_type = input("What would you like to generate? (story/poem/article): ")

        print("\nGenerating... please wait\n")
        result = generate_content(topic, content_type)

        print("--- Generated Content ---")
        print(result)
        print("\n" + "=" * 50 + "\n")


if __name__ == "__main__":
    main()
