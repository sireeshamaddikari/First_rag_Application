import os
import streamlit as st
from dotenv import load_dotenv
from mistralai.client import Mistral

# Load API Key
load_dotenv()
api_key = os.getenv("MISTRAL_API_KEY")

client = Mistral(api_key=api_key)

# Load Company Policy
with open("company_policy.txt", "r", encoding="utf-8") as file:
    document = file.read()

# Split into Chunks
chunks = document.split("----------------------------------------")

# ---------------- UI ---------------- #

st.set_page_config(
    page_title="Company Policy Assistant",
    page_icon="🤖"
)

st.title("🤖 Company Policy Assistant")
st.write("Ask questions about the company policy.")

question = st.text_input("Ask your question")

if st.button("Get Answer"):

    if question == "":
        st.warning("Please enter a question.")
        st.stop()

    context = ""

    # Retrieve Matching Chunks
    for chunk in chunks:
        for word in question.lower().split():
            if word in chunk.lower():
                context += chunk + "\n"
                break

    if context == "":
        st.error("No relevant information found.")
        st.stop()

    prompt = f"""
You are an HR assistant.

Answer ONLY using the context below.

Context:
{context}

Question:
{question}

If the answer is not available in the context,
reply:

I don't know based on the document.
"""

    with st.spinner("Generating Answer..."):

        response = client.chat.complete(
            model="mistral-small-latest",
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )

    st.success("Answer")

    st.write(response.choices[0].message.content)