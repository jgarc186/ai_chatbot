import os
from dotenv import load_dotenv
from openai import OpenAI 
from pinecone import Pinecone

load_dotenv('.env')
llm = OpenAI()
pc = Pinecone(api_key=os.getenv("PINECONE_API_KEY"))
dense_index = pc.Index("personal-historian-app")

assistant_message = "How can I help you today?"
print(f"Assistant: {assistant_message}\n")
user_input = input("User: ")

history = [
    {
        "role": "developer",
        "content": f"""You are an AI historian who is knowledgable about Jose Garcia Personal notes and personal knowledge base.
        """
    },
    {
        "role": "assistant",
        "content": assistant_message
    },
]

while user_input != "exit":
    results = dense_index.search(
        namespace="resource",
        query={
            "top_k": 3,
            "inputs": {
                "text": user_input
            }
        }
    )

    documentation = ""
    for hit in results['result']['hits']:
        fields = hit.get('fields')
        chunk_text = fields.get('chunk_text')
        documentation += chunk_text

    history += [
        {
            "role": "user",
            "content": f"""Here are excerpts from the official Jose Garcia 
            journals and notes: {documentation}. Use whatever info from the above
            documentation excerpts (and no other info) to answer the following query: {user_input}
            """
        }
    ]

    response = llm.responses.create(
        model="gpt-4.1",
        temperature=0,
        input=history
    )

    print(f"\nAssistant: {response.output_text}")

    user_input = input("\nUser: ")

    history += [
        {
            "role": "assistant",
            "content": response.output_text
        },
        {
            "role": "user",
            "content": user_input
        }
    ]

