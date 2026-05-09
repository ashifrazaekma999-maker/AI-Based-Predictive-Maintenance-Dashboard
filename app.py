import gradio as gr
import random
import numpy as np
import matplotlib.pyplot as plt
import requests
from sklearn.ensemble import RandomForestClassifier

# ---------------- ML MODEL ----------------
X = np.random.rand(300, 2) * 100
y = [(1 if v > 65 or d < 25 else 0) for v, d in X]

model = RandomForestClassifier(n_estimators=100)
model.fit(X, y)

# ---------------- SENSOR HISTORY ----------------
history_v = []
history_d = []

# ---------------- MOBILE ALERT ----------------
WEBHOOK_URL = "https://maker.ifttt.com/trigger/alert/with/key/YOUR_KEY"

def send_alert():
    try:
        requests.post(WEBHOOK_URL)
    except:
        pass

# ---------------- UPDATE FUNCTION ----------------
def update():
    vibration = random.randint(20, 100)
    distance = random.randint(10, 100)

    history_v.append(vibration)
    history_d.append(distance)

    if len(history_v) > 20:
        history_v.pop(0)
        history_d.pop(0)

    prediction = model.predict([[vibration, distance]])[0]

    status = "✅ Normal"
    if prediction == 1:
        status = "⚠️ Failure Risk Detected"
        send_alert()

    fig, ax = plt.subplots(figsize=(8, 4))
    ax.plot(history_v, label="Vibration")
    ax.plot(history_d, label="Distance")
    ax.set_title("Live Sensor Monitoring")
    ax.legend()

    return vibration, distance, status, fig

# ---------------- PROFESSIONAL UI ----------------
custom_css = """
body {
    background: linear-gradient(135deg, #0f2027, #203a43, #2c5364);
}
.gradio-container {
    background: rgba(255,255,255,0.05);
    border-radius: 20px;
    padding: 20px;
}
"""

with gr.Blocks(css=custom_css) as dashboard:
    gr.Markdown("# 🤖 Smart Predictive Maintenance Dashboard")
    gr.Markdown("AI + Data Science + Robotics Monitoring System")

    with gr.Row():
        vib = gr.Number(label="Vibration Sensor")
        dist = gr.Number(label="Distance Sensor")

    status = gr.Textbox(label="System Status")
    graph = gr.Plot()

    timer = gr.Timer(2)
    timer.tick(update, None, [vib, dist, status, graph])

dashboard.launch()