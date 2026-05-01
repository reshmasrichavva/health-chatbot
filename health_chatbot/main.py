# main.py

from knowledge_base import MedicalKnowledgeBase
from risk_analyzer import RiskAnalyzer
from diagnosis_engine import DiagnosisEngine
from temporal_tracker import TemporalTracker
from user_profile import ProfileManager

def main():
    print("🤖 Health Chatbot Running...\n")

    kb = MedicalKnowledgeBase()
    risk = RiskAnalyzer(kb)
    diagnosis = DiagnosisEngine(kb)
    tracker = TemporalTracker()
    profile_manager = ProfileManager()

    user_id = "user1"

    # Example profile
    profile_manager.update_profile(
        user_id,
        age=65,
        smoker=True,
        pre_existing_conditions=["diabetes"]
    )

    while True:
        text = input("\nEnter symptoms (exit to stop): ")

        if text.lower() == "exit":
            break

        detected = kb.find_symptom(text)

        if not detected:
            print("No symptoms detected ❌")
            continue

        print("\nDetected:")
        for s, _ in detected:
            print("-", s)

        # record
        tracker.record_symptoms(user_id, {s: 5 for s, _ in detected}, text)

        profile = profile_manager.get_or_create_profile(user_id)

        result = risk.analyze(detected, text, profile, tracker, user_id)

        print("\n=== RISK ===")
        print("Level:", result.level.name)
        print("Score:", result.score)

        print("\nRecommendation:")
        print(result.recommended_action)

        print("\n=== DIAGNOSIS ===")
        results = diagnosis.generate_differential(detected)

        for d in results:
            print(f"{d.condition.name} - {round(d.confidence*100,1)}%")

        print("\n=== TRENDS ===")
        print(tracker.generate_temporal_summary(user_id))


if __name__ == "__main__":
    main()