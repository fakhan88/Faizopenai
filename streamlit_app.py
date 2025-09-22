import streamlit as st
from openai import OpenAI

st.title("💬 Faiz Open AI")
st.write("This is a Free chatbot that uses OpenAI's developed by Faizan Anis.")

if "messages" not in st.session_state:
    st.session_state.messages = []

# OpenAI API key (hardcoded for demo; use secrets in production)
openai_api_key = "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"
if not openai_api_key:
    st.info("Please add your OpenAI API key to continue.", icon="🗝️")
else:
    client = OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=openai_api_key
    )

    # ...existing code...

    # Display the existing chat messages via `st.chat_message`.
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    # Create a chat input field to allow the user to enter a message.
    if prompt := st.chat_input("What is up?"):
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)

        stream = client.chat.completions.create(
            model="openai/gpt-oss-20b:free",
            messages=[
                {"role": m["role"], "content": m["content"]}
                for m in st.session_state.messages
            ],
            stream=True,
        )

        with st.chat_message("assistant"):
            response = st.write_stream(stream)
        st.session_state.messages.append({"role": "assistant", "content": response})   
