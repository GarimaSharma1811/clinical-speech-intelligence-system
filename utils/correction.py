from difflib import get_close_matches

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
    "pressure",
    "history",
    "issue"

]

GENERAL_WORDS = [

    "severe",
    "normal",
    "doctor",
    "problem",
    "regularly",
    "breathing",
    "prescribe",
    "throat",
    "difficulty",
    "allergic",
    "medicine",
    "history",
    "issue",
    "pressure",
    "sometimes",
    "forget",
    "taking",
    "chest",
    "pain"

]

VOCABULARY = MEDICAL_TERMS + GENERAL_WORDS

CUSTOM_CORRECTIONS = {

    "parasitamun": "paracetamol",
    "parasitamol": "paracetamol",
    "paracitamol": "paracetamol",
    "peracetamol": "paracetamol",

    "ibuprofin": "ibuprofen",

    "feaver": "fever",
    "feverte": "fever",

    "hedache": "headache",

    "infaction": "infection",

    "highpertension": "hypertension",
    "high-pertension": "hypertension",
    "hy pertension": "hypertension",
    "hyper tension": "hypertension",

    "pencil": "penicillin",
    "pencilin": "penicillin",
    "penicilin": "penicillin",

    "dibetes": "diabetes",

    "migren": "migraine",

    "dizzyness": "dizziness",

    "fatique": "fatigue",

    "antibiotix": "antibiotics",

    "asma": "asthma",

    "ishoor": "issue",

    "sivir": "severe"

}

def correct_medical_terms(text):

    words = text.split()

    corrected_words = []

    corrections_made = []

    for word in words:

        punctuation = ""

        if len(word) > 0 and word[-1] in ".,!?":

            punctuation = word[-1]

        clean_word = word.lower().strip(".,!?-")

        # STEP 1 → CUSTOM CORRECTIONS

        if clean_word in CUSTOM_CORRECTIONS:

            corrected = CUSTOM_CORRECTIONS[clean_word]

            corrections_made.append(
                (word, corrected)
            )

            corrected_words.append(
                corrected + punctuation
            )

        # STEP 2 → FUZZY MATCHING

        elif len(clean_word) > 4:

            matches = get_close_matches(
                clean_word,
                VOCABULARY,
                n=1,
                cutoff=0.80
            )

            if matches:

                corrected = matches[0]

                if corrected != clean_word:

                    corrections_made.append(
                        (word, corrected)
                    )

                corrected_words.append(
                    corrected + punctuation
                )

            else:

                corrected_words.append(word)

        else:

            corrected_words.append(word)

    corrected_text = " ".join(corrected_words)

    return corrected_text, corrections_made