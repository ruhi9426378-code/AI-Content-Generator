# AI Content Generator

An AI-powered application that generates short stories, poems, or articles based on a user-provided topic, using Google's Gemini API.

## Project Overview

This project was developed as part of the Applied AI Internship. It demonstrates how generative AI models can be used to create custom text content (stories, poems, and articles) through simple prompt engineering, using Google's Gemini API.

## Features

- Generate a story, poem, or article on any topic
- Simple command-line interface
- Continuous generation loop for creating multiple pieces of content in one session
- Powered by Google's Gemini (gemini-flash-latest) model

## Tools and Technologies

- Python 3
- Google Gen AI SDK (google-genai)
- Gemini API (gemini-flash-latest model)

## Installation and Setup

1. Clone this repository using git clone, then move into the project folder.
2. Install dependencies by running: pip install -r requirements.txt
3. Get a free Gemini API key from Google AI Studio (aistudio.google.com/apikey)
4. Open app.py and replace "YOUR_API_KEY_HERE" with your actual API key.

## Usage

Run the script using: python app.py

You will be prompted to:
1. Enter a topic (example: friendship)
2. Choose a content type (story, poem, or article)

The AI-generated content will be displayed in the terminal. Type exit to quit the program.

## Example

Enter a topic (or type 'exit' to quit): friendship
What would you like to generate? (story/poem/article): story

Generated content will appear here.

## Author

Developed as part of the Applied AI Internship.

## License

This project is for educational purposes as part of an internship submission.
