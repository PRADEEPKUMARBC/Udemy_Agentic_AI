from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()  # Load environment variables from .env file

client = OpenAI()  # Initialize the OpenAI client

response = client.chat.completions.create(
    model="gpt-4.1-mini",
    messages=[
        {
            "role": "system",
            "content": [
                {"type": "text", "text": "Generate a caption for this image in about 50 words."},
                {"type": "image", "image_url": "https://images.unsplash.com/photo-1506744038136-46273834b3fb"}
            ]}
    ]
)

print("Response:", response.choices[0].message["content"][0]["text"])