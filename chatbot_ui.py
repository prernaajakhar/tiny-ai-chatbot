import streamlit as st
import openai

# Insert your API key here
openai.api_key = os.getenv("OPENAI_API_KEY")
def get_ai_answer(question):
    try:
        response = openai.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You are a helpful assistant."},
                {"role": "user", "content": question}
            ]
        )
        return response.choices[0].message.content.strip()
    except Exception as e:
        # Fallback to mock response
        return "This is a placeholder answer. Replace with OpenAI API key for real AI responses."

# Streamlit UI
st.title("Tiny AI Chatbot")
st.write("Ask a question and get an AI answer!")

# Store chat history in session
if "history" not in st.session_state:
    st.session_state.history = []

user_input = st.text_input("Your question:")

if st.button("Ask") and user_input:
    answer = get_ai_answer(user_input)
    st.session_state.history.append((user_input, answer))

# Display chat history
for q, a in st.session_state.history:
    st.markdown(f"**You:** {q}")
    st.markdown(f"**Bot:** {a}")
