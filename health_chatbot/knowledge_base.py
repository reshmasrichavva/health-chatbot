class MedicalKnowledgeBase:

    def __init__(self):

        # 🔥 Symptom dictionary (grouped)
        self.symptom_map = {

            "fever": ["fever", "temperature", "high temp", "chills"],
            "headache": ["headache", "head pain", "migraine"],
            "body_pain": ["body pain", "muscle pain", "body ache", "pain all over"],
            "fatigue": ["tired", "fatigue", "weakness", "low energy"],
            "cold": ["cold", "cough", "sneezing", "runny nose"],
            "sore_throat": ["throat pain", "sore throat"],
            "chest_pain": ["chest pain", "chest tightness"],
            "shortness_of_breath": ["shortness of breath","breath shortness"],
            "heart_palpitations": ["fast heartbeat", "palpitations"],
            "nausea": ["nausea", "vomiting", "throwing up"],
            "diarrhea": ["loose motion", "diarrhea"],
            "constipation": ["constipation"],
            "abdominal_pain": ["stomach pain", "abdominal pain"],
            "back_pain": ["back pain", "lower back pain"],
            "joint_pain": ["joint pain", "knee pain"],
            "dizziness": ["dizzy", "dizziness", "lightheaded"],
            "skin_rash": ["rash", "skin allergy"],
            "itching": ["itching", "itchy skin"],
            "swelling": ["swelling"],
            "weight_loss": ["weight loss"],
            "weight_gain": ["weight gain"],
            "anxiety": ["anxiety", "stress", "panic"],
            "depression": ["depressed", "sadness"],
            "insomnia": ["can't sleep", "insomnia"],
            "blurred_vision": ["blurred vision"],
            "ear_pain": ["ear pain"],
            "tooth_pain": ["tooth pain"],
            "hair_loss": ["hair fall", "hair loss"],
            "urination_issue": ["painful urination", "frequent urination"]
        } 

    def find_symptom(self, text):
        text = text.lower()
        detected = []

        # 🔍 match symptoms
        for symptom, keywords in self.symptom_map.items():
            for word in keywords:
                if word in text:
                    detected.append((symptom, None))
                    break

        # 🔥 fallback (VERY IMPORTANT)
        if not detected:
            if "pain" in text:
                detected.append(("body_pain", None))
            elif "feels sick" in text:
                detected.append(("fatigue", None))

        return detected