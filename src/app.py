import streamlit as st
from chatbot_with_memory import generate_response, get_chat_history

st.set_page_config(page_title="Customer Support AI", layout="centered")

st.title("💬 Customer Support Chatbot")

customer_id = st.text_input("Customer ID", placeholder="Enter Customer ID")

if customer_id:
    chat_history = get_chat_history(customer_id)

    # Display chat history (ChatGPT style)
    for chat in chat_history:
        with st.chat_message(chat["role"]):
            st.markdown(chat["message"])

    user_input = st.chat_input("Type your complaint...")

    if user_input:
        # Show user message
        with st.chat_message("user"):
            st.markdown(user_input)

        # Generate response
        response = generate_response(customer_id, user_input)

        # Show assistant message
        with st.chat_message("assistant"):
            st.markdown(response)
else:
    st.info("👆 Enter Customer ID to start chatting")
