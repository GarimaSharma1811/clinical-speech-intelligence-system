import re

MEDICAL_TERMS = [

    "paracetamol",
    "ibuprofen",
    "aspirin",
    "diabetes",
    "hypertension",
    "fever",
    "cough",
    "headache",
    "infection",
    "asthma",
    "temperature",
    "pain",
    "cold",
    "cancer",
    "allergy",
    "tablet",
    "medicine",
    "medicines",
    "syrup",
    "prescription",
    "nausea",
    "vomiting",
    "fatigue",
    "dizziness",
    "antibiotic",
    "antibiotics",
    "penicillin",
    "insulin",
    "migraine",
    "arthritis",
    "pneumonia",
    "tuberculosis",
    "breathing",
    "chest",
    "stomach",
    "weakness",
    "history",
    "issue",
    "pressure"

]

def extract_medical_entities(text):

    text = text.lower()

    text = re.sub(r'[^\w\s]', '', text)

    words = text.split()

    detected_terms = []

    for term in MEDICAL_TERMS:

        if term in words:

            detected_terms.append(term)

    return list(set(detected_terms))