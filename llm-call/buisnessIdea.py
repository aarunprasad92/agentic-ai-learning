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

messages = [{"role": "user", "content": "Pick a business area and propose a business idea in that area. Respond only with the business area and the business idea."}]
response = openai.chat.completions.create(model="gpt-5.4-mini", messages=messages)
business_area = response.choices[0].message.content
print(f"Business Area and Idea: {business_area}")

message = f"""
Find a pain point in the following business area, something that is a problem for people in that business area, and ripe for an agentic solution:
{business_area}

Give me a concise description of the pain point
"""
messages = [{"role": "user", "content": message}]
response = openai.chat.completions.create(model="gpt-5.4-mini", messages=messages)

pain_point = response.choices[0].message.content
print(f"Pain Point: {pain_point}")

message = f"""
Propose an agentic solution to the following pain point in the business area of {business_area}:
{pain_point}

Give me a concise description of the proposed solution
"""
messages = [{"role": "user", "content": message}]
response = openai.chat.completions.create(model="gpt-5.4-mini", messages=messages)

solution = response.choices[0].message.content
print(f"Proposed Agentic Solution: {solution}")
