import json
import pickle

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.preprocessing import LabelEncoder
from sklearn.svm import SVC

from preprocess import clean_text

with open("intents.json", "r") as file:
    data = json.load(file)

sentences = []
labels = []

for intent in data["intents"]:
    for pattern in intent["patterns"]:
        sentences.append(" ".join(clean_text(pattern)))
        labels.append(intent["tag"])

vectorizer = TfidfVectorizer()
X = vectorizer.fit_transform(sentences)

encoder = LabelEncoder()
y = encoder.fit_transform(labels)

model = SVC(kernel="linear", probability=True)
model.fit(X, y)

with open("chatbot_model.pkl", "wb") as file:
    pickle.dump((model, vectorizer, encoder), file)

print("Chatbot model trained successfully!")