import os, json
import qrcode

STATIC_DIR = os.path.join(os.path.dirname(__file__), "static")
PULSE_DIR = os.path.join(STATIC_DIR, "pulsecards")

def ensure_dirs():
    os.makedirs(PULSE_DIR, exist_ok=True)

def make_pulse_qr(pulse_id: str, payload: dict):
    ensure_dirs()
    data = {"pulse_id": pulse_id, **payload}
    text = json.dumps(data, ensure_ascii=False)
    img = qrcode.make(text)
    path = os.path.join(PULSE_DIR, f"pulse_{pulse_id}.png")
    img.save(path)
    return path, f"/static/pulsecards/pulse_{pulse_id}.png"
