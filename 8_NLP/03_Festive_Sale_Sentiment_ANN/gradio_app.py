"""Festive Sale Review Sentiment — Gradio app.

Run the notebook once (it creates the artifacts/ folder), then:
    python gradio_app.py
and open http://127.0.0.1:7860
"""
import re
from pathlib import Path

import emoji
import gradio as gr
import joblib
import torch
import torch.nn as nn
from nltk.stem import PorterStemmer
from sklearn.feature_extraction.text import ENGLISH_STOP_WORDS

ARTIFACTS = Path(__file__).parent / "artifacts"

# ---------- Text cleaning (same as the notebook) ----------
CHAT_PHRASES = {"paisa vasool": "value for money", "theek thaak": "okay", "ok ok": "okay"}
CHAT_WORDS = {
    "gr8": "great", "awsm": "awesome", "gud": "good", "v": "very", "tbh": "to be honest",
    "imo": "in my opinion", "pls": "please", "plz": "please", "thnx": "thanks", "thx": "thanks",
    "avg": "average", "prdct": "product", "dont": "do not",
    "bakwas": "useless", "faltu": "useless", "bekar": "bad", "accha": "good", "mast": "great", "theek": "okay",
}
STOP_WORDS = ENGLISH_STOP_WORDS - {"not", "no", "nor", "very", "but", "too", "only", "less", "more", "few"}
stemmer = PorterStemmer()


def clean_text(text):
    text = text.lower()
    text = re.sub(r"<.*?>", " ", text)
    text = re.sub(r"https?://\S+|www\.\S+", " ", text)
    text = emoji.demojize(text, delimiters=(" ", " "))
    for phrase, full in CHAT_PHRASES.items():
        text = text.replace(phrase, full)
    text = re.sub(r"[^a-z_\s]", " ", text)
    tokens = " ".join(CHAT_WORDS.get(t, t) for t in text.split()).split()
    return " ".join(stemmer.stem(t) for t in tokens if t not in STOP_WORDS)


# ---------- Model (same architecture as the notebook) ----------
class SentimentANN(nn.Module):
    def __init__(self, input_dim, num_classes=3):
        super().__init__()
        self.network = nn.Sequential(
            nn.Linear(input_dim, 128), nn.ReLU(), nn.Dropout(0.3),
            nn.Linear(128, 64), nn.ReLU(), nn.Dropout(0.3),
            nn.Linear(64, num_classes),
        )

    def forward(self, x):
        return self.network(x)


checkpoint = torch.load(ARTIFACTS / "sentiment_ann.pt", weights_only=True)
LABELS = checkpoint["labels"]
model = SentimentANN(checkpoint["input_dim"])
model.load_state_dict(checkpoint["state_dict"])
model.eval()
tfidf = joblib.load(ARTIFACTS / "tfidf.joblib")

VERDICT = {"Positive": "😊 Happy customer", "Neutral": "😐 Mixed feelings", "Negative": "😡 Unhappy customer"}


def predict(review):
    if not review.strip():
        return {}, "Type a review to analyse."
    features = torch.tensor(tfidf.transform([clean_text(review)]).toarray(), dtype=torch.float32)
    with torch.no_grad():
        probs = torch.softmax(model(features), dim=1)[0]
    scores = {label: float(p) for label, p in zip(LABELS, probs)}
    top = max(scores, key=scores.get)
    return scores, f"### {VERDICT[top]}\n**{top}** with {scores[top]:.0%} confidence"


EXAMPLES = [
    "Got it in the Diwali sale at Rs 1,299, totally worth it. Delivery in 2 days. 😍",
    "Phone is good but heats up while gaming. Camera average.",
    "Received a damaged box, return pickup cancelled twice. Worst experience.",
    "Kurti fabric is soft and colour same as shown. Paisa vasool!",
    "Mixer is very noisy, stopped working after 10 days. Bakwas product 👎",
]

with gr.Blocks(title="Festive Sale Review Sentiment") as demo:
    gr.Markdown("# 🪔 Festive Sale Review Sentiment\n"
                "A PyTorch ANN trained on 2026 Diwali-sale product reviews. Paste a review to see how a customer feels.")
    with gr.Row():
        with gr.Column(scale=3):
            review = gr.Textbox(lines=6, label="Product review", placeholder="e.g. Sound quality is great for the price...")
            with gr.Row():
                clear_btn = gr.ClearButton(review, value="Clear")
                submit_btn = gr.Button("Analyse", variant="primary")
        with gr.Column(scale=2):
            verdict = gr.Markdown()
            scores = gr.Label(num_top_classes=3, label="Probabilities")
    gr.Examples(EXAMPLES, inputs=review)

    submit_btn.click(predict, inputs=review, outputs=[scores, verdict])
    review.submit(predict, inputs=review, outputs=[scores, verdict])

if __name__ == "__main__":
    demo.launch(theme=gr.themes.Soft(primary_hue="orange"))
