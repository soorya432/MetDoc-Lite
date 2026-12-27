![MetDoc Lite | A sample Pulse Card with an illustrative QR pattern](docs/header.svg)

**MetDoc Lite** is a Flask hackathon prototype that turns a sample intake form into a summary and a QR Pulse Card. It demonstrates how data moves from a web form through Python rules to a scannable card.

[Local demo](#local-demo) · [Pulse Card contents](#inside-the-pulse-card) · [Source guide](#source-guide) · [MIT licence](LICENSE)

> [!IMPORTANT]
> Use fictional data only. The scores and suggestions demonstrate software behaviour and have no clinical validation. The SOS page is a simulation and does not contact emergency services.

## Local demo

Run these commands from the repository root in Bash. The example sets a temporary session secret and starts Flask on the local loopback interface.

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
export METDOC_SECRET="$(python -c 'import secrets; print(secrets.token_hex(32))')"
python -m flask --app app run --host 127.0.0.1 --port 5000
```

On Windows PowerShell, activate with `.venv\Scripts\Activate.ps1` and set the secret with `$env:METDOC_SECRET = python -c "import secrets; print(secrets.token_hex(32))"`.

1. Open [localhost on port 5000](http://127.0.0.1:5000) and complete the form with invented values.
2. Review the summary. Change one input and compare the outputs to see how the rules work.
3. Open the Pulse Card and scan the generated image with a QR reader to inspect its contents.

## Inside the Pulse Card

The QR code holds JSON directly. Anyone with a copy can read its contents.

| Field | Meaning |
| --- | --- |
| `pulse_id` | Short identifier generated for the submission |
| `name`, `age` | Values entered on the form |
| `summary` | Text produced by the scoring rules |
| `timestamp` | Time of generation in UTC |

The app saves each image under `static/pulsecards/`. The latest form and result also remain in the browser session. After a demo, remove the generated images and clear the site’s cookies. The repository ignores newly generated cards.

## Source guide

| Component | Responsibility |
| --- | --- |
| [Flask routes](app.py) | Receive form data, manage the session and render the results, card and SOS pages |
| [Scoring rules](risk_model.py) | Apply explicit thresholds and assign summary categories |
| [Planner](planner.py) | Select example text from predefined rules |
| [QR generator](utils.py) | Serialise the card payload and save a PNG |
| [Templates](templates/) | Present the form and results in the browser |

---

[Soorya Kiran S R](https://github.com/soorya432) · [MIT licence](LICENSE)
