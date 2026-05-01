from sklearn.tree import DecisionTreeClassifier
import numpy as np

# 🧾 Features:
# fever, headache, chest_pain, shortness_of_breath,
# body_pain, fatigue, cold

X = np.array([
    [1,1,0,0,1,1,0],   # fever + headache + body pain + fatigue
    [1,0,0,0,1,0,1],   # fever + body pain + cold
    [0,1,0,0,0,1,0],   # headache + fatigue
    [0,0,1,1,0,0,0],   # chest pain + breath → heart
    [0,0,0,0,1,1,0],   # body pain + fatigue
    [0,0,0,0,0,1,1],   # fatigue + cold
    [0,1,0,0,0,0,0],   # headache only
])

# 🎯 Labels
y = np.array([
    0,  # Viral Infection
    0,
    1,  # Migraine
    2,  # Heart Problem
    3,  # Muscle Pain
    0,  # Infection
    1
])

# 🧠 Disease names
diseases = [
    "Viral Infection",
    "Migraine",
    "Heart Problem",
    "Muscle Pain"
]

# 🤖 Train model
model = DecisionTreeClassifier()
model.fit(X, y)

# 🔮 Prediction function
def predict(symptoms):
    vec = [
        int("fever" in symptoms),
        int("headache" in symptoms),
        int("chest_pain" in symptoms),
        int("shortness_of_breath" in symptoms),
        int("body_pain" in symptoms),
        int("fatigue" in symptoms),
        int("cold" in symptoms)
    ]

    pred = model.predict([vec])[0]
    return diseases[pred]