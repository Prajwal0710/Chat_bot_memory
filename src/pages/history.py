import streamlit as st
from chatbot_with_memory import get_chat_history, load_memory

st.set_page_config(page_title="Conversation History", layout="centered")

st.title("📜 Conversation History")

memory = load_memory()
customer_ids = list(memory.keys())

# Case 1: No chats at all
if not customer_ids:
    st.info("No conversations found.")
else:
    selected_customer = st.selectbox(
        "Select Customer ID",
        customer_ids
    )

    history = get_chat_history(selected_customer)

    # Case 2: Customer exists but no messages
    if not history:
        st.info("No conversations for this customer.")
    else:
        st.markdown(f"### 💬 Chat with **{selected_customer}**")

        for chat in history:
            with st.chat_message(chat["role"]):
                st.markdown(chat["message"])
