import tkinter as tk
from tkinter import scrolledtext
from chatbot import get_response, speak_text, listen_voice
def voice_input():
    message = listen_voice()
    if message:
        entry.delete(0, tk.END)
        entry.insert(0, message)
        send_message()
def send_message():
    message = entry.get().strip()

    if not message:
        return

    chat_area.config(state=tk.NORMAL)
    chat_area.insert(tk.END, "You: " + message + "\n")

    response = get_response(message)
    speak_text(response)
    chat_area.insert(tk.END, "Bot: " + response + "\n\n")

    chat_area.config(state=tk.DISABLED)
    entry.delete(0, tk.END)
    chat_area.see(tk.END)


root = tk.Tk()
root.title("AI Chat Assistant")
root.geometry("600x650")
root.configure(bg="#1e1e2e")

title = tk.Label(
    root,
    text="AI CHAT ASSISTANT",
    font=("Arial", 20, "bold"),
    bg="#1e1e2e",
    fg="white"
)
title.pack(pady=15)

chat_area = scrolledtext.ScrolledText(
    root,
    wrap=tk.WORD,
    font=("Arial", 12),
    bg="#28283d",
    fg="white",
    state=tk.DISABLED
)
chat_area.pack(padx=20, pady=10, fill=tk.BOTH, expand=True)

entry = tk.Entry(
    root,
    font=("Arial", 13),
    bg="white"
)
entry.pack(padx=20, pady=10, fill=tk.X)

send_button = tk.Button(
    root,
    text="SEND",
    font=("Arial", 12, "bold"),
    bg="#4169e1",
    fg="white",
    command=send_message
)
send_button.pack(pady=5)
voice_button = tk.Button(
    root,
    text="🎤 VOICE INPUT",
    font=("Arial", 12, "bold"),
    bg="#228B22",
    fg="white",
    command=voice_input
)
voice_button.pack(pady=5)
entry.bind("<Return>", lambda event: send_message())

root.mainloop()