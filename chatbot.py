import openai
import os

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

def main():
    print("Welcome to Tiny AI Chatbot! Type 'exit' to quit.")
    history = []

    while True:
        question = input("You: ")
        if question.lower() == "exit":
            print("Goodbye!")
            break
        answer = get_ai_answer(question)
        history.append((question, answer))
        print("Bot:", answer)

    # Save chat history to file
    with open("chat_log.txt", "w") as f:
        for q, a in history:
            f.write(f"You: {q}\nBot: {a}\n\n")

if __name__ == "__main__":
    main()
