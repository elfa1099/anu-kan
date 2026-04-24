import json
import tkinter as tk
from tkinter import scrolledtext
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Load dataset
with open("dataset.json", "r", encoding="utf-8") as f:
    data = json.load(f)

questions = [item["pertanyaan"] for item in data]
answers = [item["jawaban"] for item in data]

# NLP Training
vectorizer = TfidfVectorizer()
X = vectorizer.fit_transform(questions)

# Fungsi cari jawaban
def chatbot_response(user_text):
    user_vec = vectorizer.transform([user_text.lower()])
    similarity = cosine_similarity(user_vec, X)

    index = similarity.argmax()
    score = similarity[0][index]

    if score > 0.3:
        return answers[index]
    else:
        return "Maaf bro, saya belum mengerti pertanyaan itu."

# Fungsi kirim chat
def send_message():
    user_text = entry.get()

    if user_text.strip() == "":
        return

    chat.insert(tk.END, "Kamu: " + user_text + "\n")
    response = chatbot_response(user_text)
    chat.insert(tk.END, "Bot : " + response + "\n\n")

    entry.delete(0, tk.END)
    chat.see(tk.END)

# GUI
root = tk.Tk()
root.title("🤖 Chatbot AI Kampus")
root.geometry("550x650")
root.config(bg="#0f172a")

title = tk.Label(root, text="🤖 Chatbot AI Kampus",
                 bg="#2563eb", fg="white",
                 font=("Arial", 18, "bold"), pady=12)
title.pack(fill="x")

chat = scrolledtext.ScrolledText(root,
                                 font=("Arial", 12),
                                 wrap=tk.WORD)
chat.pack(padx=10, pady=10, fill="both", expand=True)

chat.insert(tk.END, "Bot : Halo bro 👋 Silakan tanya apa saja.\n\n")

frame = tk.Frame(root)
frame.pack(fill="x", padx=10, pady=10)

entry = tk.Entry(frame, font=("Arial", 12))
entry.pack(side="left", fill="x", expand=True, padx=(0,10))

btn = tk.Button(frame,
                text="Kirim",
                bg="#2563eb",
                fg="white",
                font=("Arial", 12),
                command=send_message)
btn.pack(side="right")

root.bind('<Return>', lambda event: send_message())

root.mainloop()