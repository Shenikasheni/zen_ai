from openai import OpenAI
import os 
from dotenv import load_dotenv

load_dotenv()

api_key=os.getenv("OPENAI_API_KEY")

client=OpenAI(api_key=api_key)

def genearte_ai_reply(message:str):
     response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "user", "content": message}
        ]
     )
     return response.choices[0].message.content