from ollama import chat

# Step 1: Read the document
with open("company_policy.txt", "r") as file:
    document = file.read()

# Step 2: Split into chunks
chunks = document.split("----------------------------------------")

# Step 3: Ask the user
question = input("Ask your question: ")

context = ""

# Step 4: Retrieve relevant chunk
for chunk in chunks:

    for word in question.lower().split():

        if word in chunk.lower():
            context += chunk + "\n"
            break

# Step 5: If nothing found
if context == "":
    print("No relevant information found.")
    exit()

# Step 6: Create Prompt
prompt = f"""
You are an HR assistant.

Answer ONLY using the context below.

Context:
{context}

Question:
{question}

If the answer is not present in the context,
reply:
"I don't know based on the document."
"""

# Step 7: Ask Ollama
response = chat(
    model="llama3.2",
    messages=[
        {
            "role": "user",
            "content": prompt
        }
    ]
)

# Step 8: Print answer
print("\nAnswer:\n")
print(response.message.content)