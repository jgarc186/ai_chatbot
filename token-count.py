import tiktoken

encoding = tiktoken.encoding_for_model("gpt-4")

with open("/Users/josegarcia/developer/second-brain/gratitude.md", "r", encoding="utf-8") as file:
    text = file.read()

num_tokens = len(encoding.encode(text))

print(f"Token count: {num_tokens}")
