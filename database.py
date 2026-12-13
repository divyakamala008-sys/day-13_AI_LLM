
chat_history = []

def save_message(role, message):
    chat_history.append({
        "role": role,
        "message": message
    })

def get_chat_history():
    return chat_history

def clear_chat_history():
    chat_history.clear()
