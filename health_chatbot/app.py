from flask import Flask, request, jsonify, render_template

from knowledge_base import MedicalKnowledgeBase
from risk_analyzer import RiskAnalyzer
from diagnosis_engine import DiagnosisEngine
from temporal_tracker import TemporalTracker
from user_profile import ProfileManager
from ml_model import predict
from rag_engine import RAGEngine

app = Flask(__name__)

# 🔥 Initialize systems
kb = MedicalKnowledgeBase()
risk_analyzer = RiskAnalyzer(kb)
diagnosis_engine = DiagnosisEngine(kb)
tracker = TemporalTracker()
profile_manager = ProfileManager()
rag = RAGEngine()

user_id = "user1"

# 🏠 Dashboard
@app.route('/')
def home():
    return render_template("dashboard.html")

# 💬 Chat page
@app.route('/chatpage')
def chatpage():
    return render_template("chat.html")

# 🤖 Chat API
@app.route('/chat', methods=['POST'])
def chat():
    try:
        user_input = request.json.get('message', '').lower()

        if not user_input:
            return jsonify({"response": "⚠️ Please type something.", "score": 20})

        profile = profile_manager.get_or_create_profile(user_id)

        # 👤 Detect age naturally (optional)
        if profile.age is None and user_input.isdigit():
            profile.age = int(user_input)
            return jsonify({
                "response": "Got it 👍 Tell me what you're feeling.",
                "score": 20
            })

        # 🚬 Detect smoking casually
        if "smoke" in user_input:
            profile.smoker = "yes" in user_input

        # 🤒 Detect symptoms
        detected = kb.find_symptom(user_input)

        if not detected:
            return jsonify({
                "response": "🤔 I couldn’t fully understand. Try symptoms like fever, body pain, chest pain.",
                "score": 20
            })

        # 📊 Track history
        tracker.record_symptoms(user_id, [s for s, _ in detected], user_input)

        # 🚨 Risk analysis
        risk = risk_analyzer.analyze(detected, user_input, profile, tracker, user_id)

        # 🧠 Diagnosis
        diagnosis = diagnosis_engine.generate_differential(detected)

        # 🤖 ML Prediction
        symptom_names = [s for s, _ in detected]
        ml_result = predict(symptom_names)

        # 🔥 RAG EXPLANATION (MAJOR FEATURE)
        rag_text = rag.generate(user_input)

        # 🔮 Forecast
        if risk.score > 70:
            forecast = "⚠️ This may require immediate medical attention."
        elif risk.score > 30:
            forecast = "⚠️ Monitor your symptoms carefully."
        else:
            forecast = "✅ You seem stable. Rest and stay hydrated."

        # 🧠 FINAL PROFESSIONAL RESPONSE
        response = f"""
🧠 AI HEALTH ANALYSIS

━━━━━━━━━━━━━━━━━━━━━━━

🚨 Risk Level: {risk.level.name}
💯 Health Score: {round(risk.score,1)}/100

🤖 Likely Condition:
• {ml_result}

💊 Recommendation:
{risk.recommended_action}

🧠 Other Possible Conditions:
"""

        for d in diagnosis:
            response += f"• {d.condition.name}\n"

        # 🔥 ADD RAG OUTPUT HERE
        response += f"""

━━━━━━━━━━━━━━━━━━━━━━━
{rag_text}

🔮 Forecast:
{forecast}

👉 You can tell me more symptoms anytime.
"""

        return jsonify({
            "response": response,
            "score": risk.score
        })

    except Exception as e:
        print("ERROR:", e)
        return jsonify({
            "response": "⚠️ Server error occurred.",
            "score": 20
        })


if __name__ == '__main__':
    app.run(debug=True)