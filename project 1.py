import tkinter as tk
from tkinter import scrolledtext


# --------------------------
# Chatbot Logic (if-else)
# --------------------------
def get_response(user_input):
    user_input = user_input.lower().strip()

    # Greetings
    if user_input in ["hi", "hello", "hey"]:
        return "Hello! How can I help you today?"

    # Asking name
    elif "your name" in user_input:
        return "I am a Rule-Based AI Chatbot."

    # How are you
    elif "how are you" in user_input:
        return "I'm doing great! Thanks for asking."
        
    elif "python" in user_input:
        return "Python is a popular programming language."

    elif "ai" in user_input:
        return "Artificial Intelligence enables machines to mimic human intelligence."
    
    elif "thank you" in user_input:
        return "You're welcome!"
    # Time query
    elif "time" in user_input:
        from datetime import datetime
        return "Current time is: " + datetime.now().strftime("%H:%M:%S")

    # Help
    elif "help" in user_input:
        return (
            "I can respond to:\n"
            "- Hi / Hello\n"
            "- How are you\n"
            "- Your name\n"
            "- Time\n"
            "- Bye"
        )

    # Exit commands
    elif user_input in ["bye", "exit", "quit"]:
        root.destroy()
        return "Goodbye!"

    # Default response
    else:
        return "Sorry, I don't understand that."


# --------------------------
# Send Message Function
# --------------------------
def send_message():
    user_text = entry_box.get()

    if user_text.strip() == "":
        return

    chat_area.config(state=tk.NORMAL)

    chat_area.insert(tk.END, f"You: {user_text}\n")

    response = get_response(user_text)

    chat_area.insert(tk.END, f"Bot: {response}\n\n")

    chat_area.config(state=tk.DISABLED)

    entry_box.delete(0, tk.END)

    chat_area.yview(tk.END)


# --------------------------
# GUI Window
# --------------------------
root = tk.Tk()
root.title("Rule-Based AI Chatbot")
root.geometry("600x500")
root.resizable(False, False)

# Heading
title_label = tk.Label(
    root,
    text="🤖 Rule-Based AI Chatbot",
    font=("Arial", 16, "bold")
)
title_label.pack(pady=10)

# Chat Area
chat_area = scrolledtext.ScrolledText(
    root,
    wrap=tk.WORD,
    width=70,
    height=20,
    state=tk.DISABLED
)
chat_area.pack(padx=10, pady=10)

# Input Frame
input_frame = tk.Frame(root)
input_frame.pack(pady=5)

entry_box = tk.Entry(
    input_frame,
    width=50,
    font=("Arial", 12)
)
entry_box.grid(row=0, column=0, padx=5)

send_button = tk.Button(
    input_frame,
    text="Send",
    width=12,
    command=send_message
)
send_button.grid(row=0, column=1)

# Enter key support
root.bind(
    "<Return>",
    lambda event: send_message()
)

# Welcome Message
chat_area.config(state=tk.NORMAL)
chat_area.insert(
    tk.END,
    "Bot: Hello! I am your Rule-Based AI Chatbot.\n"
    "Type 'help' to see available commands.\n\n"
)
chat_area.config(state=tk.DISABLED)

root.mainloop()