import nltk
import re

from nltk.stem import PorterStemmer
from nltk.tokenize import wordpunct_tokenize

stemmer = PorterStemmer()

def clean_text(text):
    text = text.lower()
    text = re.sub(r'[^a-zA-Z\s]', '', text)
    words = wordpunct_tokenize(text)
    words = [stemmer.stem(word) for word in words]
    return words
    