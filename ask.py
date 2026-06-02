from openai import OpenAI
client = OpenAI(base_url = "http://localhost:8000/v1" , api_key = "empty")
response = client.chat.completions.create(model = "Qwen/Qwen3-0.6B" , messages = [{"role":"user", 
 "content" : "How to best learn Phys201 , electromagnetism , the concepts?"}] )
print(response.choices[0].message.content)