from typing import Dict

def make_plan(results: Dict, data: Dict) -> Dict:
    bmi = results.get("bmi", 0)
    diet, workout, tips = [], [], []

    if bmi >= 30 or results["obesity"]["level"] == "high":
        diet += [
            "Calorie deficit (~300–500 kcal below maintenance)",
            "High-protein meals; plenty of veggies",
            "Swap refined carbs for whole grains",
            "Avoid sugary drinks; 2–3L water/day",
        ]
        workout += [
            "Daily brisk walk 30–45 min",
            "3x/week bodyweight strength (push/pull/squats/planks)",
        ]
    else:
        diet += [
            "Balanced plate: 1/2 veggies, 1/4 protein, 1/4 complex carbs",
            "Healthy fats (nuts/olive oil) in moderation",
        ]
        workout += [
            "5 days/week: 20–30 min moderate cardio",
            "2–3 days/week strength or yoga",
        ]

    if results["hypertension"]["level"] != "low":
        diet += ["Low-salt (DASH-style); avoid packaged snacks"]
        tips += ["Monitor BP weekly; follow up if >=130/85 consistently"]

    if results["diabetes"]["level"] != "low":
        diet += ["Low-GI carbs; smaller frequent meals; avoid heavy late dinners"]
        tips += ["Track fasting sugar; consider HbA1c test"]

    if results["heart"]["level"] != "low":
        diet += ["Add fiber (greens, oats); reduce saturated fats"]
        workout += ["Cardio 30–40 min most days"]
        tips += ["Discuss lipid profile with a clinician"]

    tips += [
        "Sleep 7–8h; manage stress (breathing/meditation)",
    ]

    return {"diet": diet, "workout": workout, "tips": tips}
