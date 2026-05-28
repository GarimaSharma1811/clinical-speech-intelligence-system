import re
from jiwer import wer

def normalize_text(text):

    text = text.lower()

    text = re.sub(r'[^\w\s]', '', text)

    text = re.sub(r'\s+', ' ', text).strip()

    return text


def calculate_wer(reference, hypothesis):

    reference = normalize_text(reference)

    hypothesis = normalize_text(hypothesis)

    error = wer(reference, hypothesis)

    return round(error * 100, 2)