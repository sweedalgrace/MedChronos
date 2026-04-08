import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


# 🔹 VISIT SUMMARY
def generate_summary(events):
    if not events:
        return "No medical events found."

    text_data = ""
    for event in events:
        text_data += f"- {event.title} (Type: {event.event_type}, Severity: {event.severity})\n"

    prompt = f"""
    You are a medical assistant.
    Summarize the patient's recent medical events:

    {text_data}
    """

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "You are a helpful medical assistant."},
            {"role": "user", "content": prompt}
        ]
    )

    return response.choices[0].message.content


# 🔹 PATTERN DETECTION
def detect_patterns(events):
    if not events:
        return "No data available to detect patterns."

    text_data = ""
    for event in events:
        text_data += f"- {event.title} (Severity: {event.severity}, Date: {event.event_date})\n"

    prompt = f"""
    Analyze the following medical events and identify patterns or trends:

    {text_data}
    """

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "You are a medical analyst."},
            {"role": "user", "content": prompt}
        ]
    )

    return response.choices[0].message.content


# 🔹 FREE QUERY
def answer_query(events, question):
    if not events:
        return "No data available."

    text_data = ""
    for event in events:
        text_data += f"- {event.title} (Type: {event.event_type}, Severity: {event.severity})\n"

    prompt = f"""
    Based on the following medical data:

    {text_data}

    Answer this question:
    {question}
    """

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "You are a medical assistant."},
            {"role": "user", "content": prompt}
        ]
    )

    return response.choices[0].message.content

