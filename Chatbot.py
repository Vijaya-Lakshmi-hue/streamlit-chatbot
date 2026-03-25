import streamlit as st
import requests
import os

st.title("CHATBOT")

API_KEY ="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"

if "chat" not in st.session_state:
    st.session_state.chat = []

user_input = st.text_input("Ask something")

if st.button("Send") and user_input:
    st.session_state.chat.append(("You", user_input))

    try:
        with st.spinner("Thinking... 🤔"):

            url = "https://openrouter.ai/api/v1/chat/completions"

            headers = {
                "Authorization": f"Bearer {API_KEY}",
                "Content-Type": "application/json",
                
            }

            data = {
                "model": "meta-llama/llama-3-8b-instruct",  # ✅ good free model
                "messages": [
                    {"role": "user", "content": user_input}
                ]
            }

            response = requests.post(url, headers=headers, json=data)

            if response.status_code != 200:
                reply = f"⚠️ Error {response.status_code}"
            else:
                res = response.json()
                reply = res["choices"][0]["message"]["content"]

    except Exception as e:
        reply = f"⚠️ Error: {e}"

    st.session_state.chat.append(("Bot", reply))

for sender, msg in st.session_state.chat:
    st.write(f"{sender}: {msg}")
