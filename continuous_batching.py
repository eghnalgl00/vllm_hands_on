import asyncio
from openai import AsyncOpenAI

client = AsyncOpenAI(
    base_url="http://localhost:8000/v1",
    api_key="dummy"
)

prompts = [
    "Write a detailed essay on the history of the Roman Empire.",
    "Explain the entire theory of relativity step by step.",
    "Write a long short story about a robot that falls in love.",
    "Describe in detail how the internet works from physical cables to your browser.",
    "Explain quantum mechanics from first principles, in depth.",
    "Explain the roles of mosquitoes in wildlife.",
    "Write an email that i can send my boss to say I cannot come to work tomorrow.",
    "Give a local Italian dish recipe with lemon in it.",
    "How were the Pyramids constructed?",
    "How to speak Chinese as an American?",
    "Explain 7 fundamental arts.",
    "Write a comprehensive history of the Byzantine Empire.",
    "Explain how neural networks learn, from backpropagation to optimizers, in depth.",
    "Write a long story about an astronaut stranded alone on Mars.",
    "Describe in detail how a modern CPU works, from transistors to instruction pipelines.",
    "Explain the theory of evolution from first principles with detailed examples.",
    "Write a detailed analysis of the causes and consequences of World War I.",
    "Explain how the human immune system works from first principles.",
    "Write a long story about a medieval blacksmith who discovers electricity.",
    "Describe in detail how GPS satellites calculate your position on Earth.",
    "Explain the entire history of mathematics from ancient Greece to modern times.",

]

async def send_request(prompt, request_id):
    print(f"[{request_id}] → sending")
    response = await client.chat.completions.create(
        model="Qwen/Qwen3-0.6B",
        messages=[{"role": "user", "content": prompt}],
        max_tokens=8000,
    )
    result = response.choices[0].message.content
    print(f"[{request_id}] ← done: {result[:6000]}...")

async def main():
    tasks = [send_request(p, i) for i, p in enumerate(prompts)]
    await asyncio.gather(*tasks)

asyncio.run(main())