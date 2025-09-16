def _bmi(weight_kg: float, height_cm: float) -> float:
    try:
        h = height_cm / 100.0
        return round(weight_kg / (h * h), 1) if h > 0 else 0.0
    except Exception:
        return 0.0

def assess_risks(data: dict) -> dict:
    age = data.get("age", 0)
    bmi = _bmi(data.get("weight_kg", 0.0), data.get("height_cm", 0.0))
    sys_ = data.get("systolic", 0)
    dia_ = data.get("diastolic", 0)
    sugar = data.get("fasting_sugar", 0.0)
    activity = data.get("activity", "low")
    smoker = data.get("smoker", False)
    fam = data.get("family_history", False)

    def bucket(score):
        if score >= 70: return "high"
        if score >= 40: return "moderate"
        return "low"

    # Hypertension
    h_score = 0
    if sys_ >= 140 or dia_ >= 90: h_score += 70
    elif sys_ >= 130 or dia_ >= 85: h_score += 50
    elif sys_ >= 120 or dia_ >= 80: h_score += 30
    h_score += 10 if age >= 45 else 0
    h_score += 10 if smoker else 0

    # Diabetes
    d_score = 0
    if sugar >= 126: d_score += 80
    elif sugar >= 110: d_score += 55
    elif sugar >= 100: d_score += 35
    d_score += 10 if bmi >= 30 else 0
    d_score += 5 if fam else 0

    # Obesity
    o_score = 0
    if bmi >= 30: o_score = 80
    elif bmi >= 25: o_score = 55
    elif bmi >= 23: o_score = 40
    o_score += 10 if activity == "low" else 0

    # Heart disease (composite)
    c_score = 0
    c_score += 20 if age >= 45 else 0
    c_score += 15 if smoker else 0
    c_score += 10 if fam else 0
    c_score += 15 if h_score >= 70 else (10 if h_score >= 40 else 0)
    c_score += 15 if d_score >= 70 else (10 if d_score >= 40 else 0)
    c_score += 10 if bmi >= 30 else (5 if bmi >= 25 else 0)

    out = {
        "bmi": bmi,
        "hypertension": {"score": min(h_score, 100), "level": bucket(h_score)},
        "diabetes": {"score": min(d_score, 100), "level": bucket(d_score)},
        "obesity": {"score": min(o_score, 100), "level": bucket(o_score)},
        "heart": {"score": min(c_score, 100), "level": bucket(c_score)},
    }

    # Summary string for Pulse Card
    risks_sorted = sorted(
        [(k, v["level"]) for k, v in {
            "Hypertension": out["hypertension"],
            "Diabetes": out["diabetes"],
            "Obesity": out["obesity"],
            "Heart": out["heart"],
        }.items()],
        key=lambda x: ["low","moderate","high"].index(x[1]) if x[1] in ["low","moderate","high"] else 99
    )
    out["summary"] = ", ".join([f"{k}:{lvl}" for k, lvl in risks_sorted])
    return out
