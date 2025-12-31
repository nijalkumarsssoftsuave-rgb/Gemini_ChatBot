import streamlit as st
from service import get_gemini_response
from db import save_chat, get_last_5_pairs

st.set_page_config(page_title="Gemini Chatbot")

st.title("💬 Gemini QA Chatbot")

user_id = st.text_input("Enter your User ID", placeholder="e.g. user1")

if not user_id:
    st.warning("Please enter a User ID to continue")
    st.stop()

st.subheader("📜 Chat History (Last 5 Pairs)")

history = get_last_5_pairs(user_id)

for chat in history:
    if chat["role"] == "user":
        st.chat_message("user").write(chat["content"])
    else:
        st.chat_message("assistant").write(chat["content"])

prompt = st.chat_input("Ask something...")

if prompt:
    st.chat_message("user").write(prompt)
    save_chat(user_id, "user", prompt)

    context = ""
    for chat in history:
        context += f"{chat['role']}: {chat['content']}\n"

    full_prompt = context + f"user: {prompt}\nassistant:"

    reply = get_gemini_response(full_prompt)

    st.chat_message("assistant").write(reply)
    save_chat(user_id, "assistant", reply)
