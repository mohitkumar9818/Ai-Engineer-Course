import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

my_api_key = os.getenv("GROQ_API_KEY")
if not my_api_key:
    raise ValueError("GROQ_API_KEY is missing. Set it in your environment or .env file.")

client = Groq(api_key=my_api_key)
model = "llama-3.3-70b-versatile"
role = "user"
prompt = "suggest me name of food compnay  "
msg_sys={
    "role":"system",
    "content" : "you are a food profesional person"
}
message = {
    "role": role,
    "content": prompt
}
messages=[msg_sys,message]
response = client.chat.completions.create(model=model, messages=messages,temperature=0)
print(response.choices[1].message.content)
