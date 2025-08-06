import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize

nltk.download('punkt')
nltk.download('stopwords')

symptom_map = {
    "fever": "You may have a viral infection or the flu.",
    "headache": "This could be due to stress or dehydration.",
    "high temperature": "This may be a sign of a fever or infection.",
    "cough": "You may have a cold or respiratory infection.",
    "nausea": "You might be experiencing a digestive issue.",
    "fatigue": "You may be low on energy due to stress or diet."
}

fallback_message = "I'm sorry, I couldn't understand your symptoms. Please try describing them again."

def process_input(user_input):
    user_input = user_input.lower()
    words = word_tokenize(user_input)
    filtered_words = [word for word in words if word not in stopwords.words("english")]

    matched_responses = []

    # Match single-word symptoms
    for word in filtered_words:
        if word in symptom_map:
            matched_responses.append(symptom_map[word])

    # Match full phrases like "high temperature"
    for phrase in symptom_map:
        if phrase in user_input:
            matched_responses.append(symptom_map[phrase])

    if matched_responses:
        return " ".join(set(matched_responses))
    else:
        return fallback_message
