import json
import os
from dotenv import load_dotenv
from openai import AzureOpenAI

load_dotenv()

client = AzureOpenAI(
    api_key=os.getenv("API_KEY"),
    azure_endpoint=os.getenv("API_ENDPOINT"),
    api_version=os.getenv("API_VERSION")
)

DEPLOYMENT = os.getenv("API_DEPLOYMENT")

# -------------------------------
# JSON MEMORY
# -------------------------------
DATA_FILE = "chat_memory.json"

def load_memory():
    if not os.path.exists(DATA_FILE):
        with open(DATA_FILE, "w") as f:
            json.dump({}, f)
    with open(DATA_FILE, "r") as f:
        return json.load(f)

def save_memory(data):
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=4)

memory_store = load_memory()

# -------------------------------
# MEMORY HELPERS
# -------------------------------
def get_chat_history(customer_id):
    return memory_store.get(customer_id, [])

def save_chat(customer_id, role, message):
    memory_store.setdefault(customer_id, []).append({
        "role": role,
        "message": message
    })
    save_memory(memory_store)

# -------------------------------
# CHAT RESPONSE
# -------------------------------
SYSTEM_PROMPT = """
You are a professional customer support agent.
You remember previous conversations with this customer.
Be polite, helpful, and concise.
"""

def generate_response(customer_id, user_message):
    history = get_chat_history(customer_id)

    messages = [{"role": "system", "content": SYSTEM_PROMPT}]

    # Add past conversation like ChatGPT memory
    for chat in history:
        messages.append({
            "role": chat["role"],
            "content": chat["message"]
        })

    # Add new user message
    messages.append({"role": "user", "content": user_message})

    response = client.responses.create(
        model=DEPLOYMENT,
        input=messages,
        temperature=0.3
    )

    assistant_reply = response.output_text

    # Save conversation
    save_chat(customer_id, "user", user_message)
    save_chat(customer_id, "assistant", assistant_reply)

    return assistant_reply
