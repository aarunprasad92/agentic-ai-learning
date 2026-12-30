from dotenv import load_dotenv

load_dotenv()  # Load environment variables from .env file

print("Environment variables loaded successfully.")

import os

openai_api_key = os.getenv('OPENAI_API_KEY')

if openai_api_key:
    print(f"OpenAI API Key exists and begins {openai_api_key[:8]}")
else:
    print("OpenAI API Key not set. Please check your .env file.")


from openai import OpenAI

openai = OpenAI()