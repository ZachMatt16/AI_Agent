import os
import argparse
from dotenv import load_dotenv
from google import genai
from google.genai import types

# Load clients
def load_client():
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    client = genai.Client(api_key=api_key)
    return client

def print_tokens(response):
    # Get metadata and check if it is None
    metadata = response.usage_metadata
    if (metadata == None):
        raise RuntimeError("Metadata was None!")

    # Get tokens and print them
    prompt_tokens = metadata.prompt_token_count
    response_tokens = metadata.candidates_token_count 
    print(f"Prompt tokens: {prompt_tokens}")
    print(f"Response tokens: {response_tokens}")
 
def main():
    # Load client and parse arguements
    client = load_client()
    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    args = parser.parse_args()

    # Get prompt and put it into a list of types.Content
    prompt = args.user_prompt
    messages = [types.Content(role="user", parts=[types.Part(text=prompt)])]

    # Print prompt
    print(f"User prompt: {prompt}")
    
    # Print tokens
    response = client.models.generate_content(model='gemini-2.5-flash', contents=messages)
    print_tokens(response)

    # Print response
    print (f"Response: \n{response.text}")

if __name__ == "__main__":
    main()
