import streamlit as st
from openai import OpenAI

# ========== CONFIGURATION ==========
st.set_page_config(page_title="AI-Powered Study Buddy", layout="wide")

st.title("📚 AI-Powered Study Buddy")
st.write("Explain topics | Summarize notes | Generate quizzes | Create flashcards")

# ========== API KEY ==========
api_key = st.text_input("Enter your OpenAI API Key:", type="password")

if api_key:
    client = OpenAI(api_key=api_key)

    # ========== FEATURE SELECTION ==========
    option = st.selectbox(
        "Choose a feature:",
        ["Explain Topic", "Summarize Notes", "Generate Quiz", "Create Flashcards"]
    )

    user_input = st.text_area("Enter your topic or paste notes here:")

    if st.button("Generate"):
        if user_input.strip() == "":
            st.warning("Please enter some text.")
        else:
            with st.spinner("Processing..."):
                
                if option == "Explain Topic":
                    prompt = f"Explain the following topic in very simple and easy language for a student:\n\n{user_input}"

                elif option == "Summarize Notes":
                    prompt = f"Summarize the following notes in short and clear bullet points:\n\n{user_input}"

                elif option == "Generate Quiz":
                    prompt = f"Create 5 multiple choice questions with answers based on:\n\n{user_input}"

                elif option == "Create Flashcards":
                    prompt = f"Create 5 flashcards in Q&A format from:\n\n{user_input}"

                response = client.chat.completions.create(
                    model="gpt-4o-mini",
                    messages=[{"role": "user", "content": prompt}],
                    temperature=0.7
                )

                result = response.choices[0].message.content
                st.subheader("Result:")
                st.write(result)

else:
    st.info("Please enter your OpenAI API key to start.")