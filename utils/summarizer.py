def generate_summary(transcript, medical_terms):

    summary = f"""
CLINICAL SUMMARY

Detected Medical Terms:
{', '.join(medical_terms)}

Conversation Summary:
{transcript[:500]}
"""

    return summary