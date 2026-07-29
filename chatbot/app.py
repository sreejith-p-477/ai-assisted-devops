import streamlit as st

st.set_page_config(page_title="Chatbot", page_icon="💬", layout="centered")

st.title("Chatbot")
st.caption("Ask a question and get a mock reply.")

if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "assistant",
            "content": "Hi! I'm a simple chatbot. How can I help you today?",
        }
    ]

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])


def generate_reply(user_message: str) -> str:
    """Return a mock chatbot response."""
    text = user_message.strip().lower()
    if not text:
        return "Please type a message and I'll respond."
    if any(word in text for word in ("hello", "hi", "hey")):
        return "Hello! Nice to meet you. What would you like to talk about?"
    if "help" in text:
        return (
            "I can chat with you using this Streamlit interface. "
            "Try asking a question, or say hello!"
        )
    if "name" in text:
        return "I'm a demo Streamlit chatbot. You can wire me up to a real model later."
    return (
        f'You said: "{user_message}"\n\n'
        "This is a mock reply. Connect an LLM or API here for real answers."
    )


if prompt := st.chat_input("Type your message..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    reply = generate_reply(prompt)
    st.session_state.messages.append({"role": "assistant", "content": reply})
    with st.chat_message("assistant"):
        st.markdown(reply)
