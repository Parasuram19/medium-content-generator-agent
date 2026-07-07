from openai import OpenAI

client = OpenAI(
  base_url="https://openrouter.ai/api/v1",
  
)

completion = client.chat.completions.create(
  extra_headers={
    "HTTP-Referer": "<YOUR_SITE_URL>", # Optional. Site URL for rankings on openrouter.ai.
    "X-OpenRouter-Title": "<YOUR_SITE_NAME>", # Optional. Site title for rankings on openrouter.ai.
  },
  extra_body={},
  model="poolside/laguna-m.1:free",#"openrouter/owl-alpha",#"meta-llama/llama-3.3-70b-instruct:free",#"qwen/qwen3-next-80b-a3b-instruct:free",#nvidia/nemotron-3-ultra-550b-a55b:free",
  messages=[
    {
      "role": "user",
      "content": "What is the meaning of life?"
    }
  ]
)
print(completion.choices[0].message.content)