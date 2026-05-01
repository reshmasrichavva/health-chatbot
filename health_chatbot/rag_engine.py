import re

class RAGEngine:

    def __init__(self):

        # 🧠 Knowledge base (expandable)
        self.documents = [
            {
                "text": "Fever is usually caused by infections such as viral or bacterial diseases. It is often accompanied by chills and sweating.",
                "keywords": ["fever", "temperature", "chills"]
            },
            {
                "text": "Body pain can result from muscle strain, viral infections, or fatigue. It is common during flu.",
                "keywords": ["body pain", "muscle pain", "body ache"]
            },
            {
                "text": "Headaches may occur due to stress, dehydration, migraine, or neurological conditions.",
                "keywords": ["headache", "migraine"]
            },
            {
                "text": "Chest pain can be a sign of heart problems, muscle strain, or respiratory issues. Immediate attention may be required.",
                "keywords": ["chest pain", "heart attack", "cardiac"]
            },
            {
                "text": "Shortness of breath may indicate respiratory infections, asthma, or heart-related issues.",
                "keywords": ["breath", "breathing problem"]
            },
            {
                "text": "Fatigue is a feeling of tiredness caused by lack of rest, stress, or illness.",
                "keywords": ["fatigue", "tired", "weakness"]
            },
            {
                "text": "Cold and cough are usually caused by viral infections affecting the upper respiratory tract.",
                "keywords": ["cold", "cough", "sneezing"]
            },
            {
                "text": "Stomach pain can occur due to indigestion, infections, or gastrointestinal disorders.",
                "keywords": ["stomach pain", "abdominal pain"]
            },
            {
                "text": "Skin rashes may result from allergies, infections, or autoimmune conditions.",
                "keywords": ["rash", "skin allergy"]
            }
        ]

    # 🔍 simple tokenizer
    def preprocess(self, text):
        return re.findall(r'\w+', text.lower())

    # 🧠 retrieval logic
    def retrieve(self, query):

        query_words = self.preprocess(query)

        scored_docs = []

        for doc in self.documents:
            score = 0

            for kw in doc["keywords"]:
                for word in query_words:
                    if word in kw:
                        score += 1

            if score > 0:
                scored_docs.append((score, doc["text"]))

        # sort by relevance
        scored_docs.sort(reverse=True)

        # return top 2 results
        return [doc for _, doc in scored_docs[:2]]

    # 🤖 final answer generator
    def generate(self, query):
        results = self.retrieve(query)

        if not results:
            return "No detailed medical information found for your symptoms."

        response = "🧠 AI Medical Insight:\n\n"

        for r in results:
            response += f"- {r}\n\n"

        return response