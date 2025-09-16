from flask import Flask, render_template, request, redirect, url_for, session
from datetime import datetime
import os, uuid

from risk_model import assess_risks
from planner import make_plan
from utils import make_pulse_qr, ensure_dirs

app = Flask(__name__)
app.secret_key = os.environ.get("METDOC_SECRET", "dev-secret-change-me")


ensure_dirs()

@app.route("/")
def home():
    return render_template("index.html")

@app.post("/predict")
def predict():
    data = {
        "name": request.form.get("name", "Anonymous"),
        "age": int(request.form.get("age", 0) or 0),
        "height_cm": float(request.form.get("height_cm", 0) or 0.0),
        "weight_kg": float(request.form.get("weight_kg", 0) or 0.0),
        "systolic": int(request.form.get("systolic", 0) or 0),
        "diastolic": int(request.form.get("diastolic", 0) or 0),
        "fasting_sugar": float(request.form.get("fasting_sugar", 0) or 0.0),
        "activity": request.form.get("activity", "low"),
        "smoker": request.form.get("smoker") == "on",
        "family_history": request.form.get("family_history") == "on",
    }

    results = assess_risks(data)
    plan = make_plan(results, data)

    # Generate Pulse Card QR
    pulse_id = str(uuid.uuid4())[:8]
    qr_path, qr_url = make_pulse_qr(
        pulse_id,
        {
            "name": data["name"],
            "age": data["age"],
            "summary": results["summary"],
            "timestamp": datetime.utcnow().isoformat() + "Z",
        },
    )

    session["last_result"] = {
        "input": data,
        "results": results,
        "plan": plan,
        "pulse": {"id": pulse_id, "qr_path": qr_path, "qr_url": qr_url},
        "time": datetime.now().strftime("%d %b %Y, %I:%M %p"),
    }

    return redirect(url_for("result"))

@app.get("/result")
def result():
    payload = session.get("last_result")
    if not payload:
        return redirect(url_for("home"))
    return render_template("result.html", **payload)

@app.get("/pulsecard")
def pulsecard():
    payload = session.get("last_result")
    if not payload:
        return redirect(url_for("home"))
    return render_template("pulsecard.html", pulse=payload["pulse"], info=payload["results"], user=payload["input"])

@app.post("/sos")
@app.get("/sos")
def sos():
    payload = session.get("last_result")
    pulse = payload.get("pulse") if payload else None
    return render_template("sos.html", pulse=pulse)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)), debug=True)
