from flask import Flask, render_template, request, jsonify
import smtplib
from email.message import EmailMessage
from twilio.rest import Client

app = Flask(__name__)

# --- 🚨 CONFIG (Unga Details) ---
TWILIO_SID = 'AC2b0dbd57ee94b91f3ad76a174f85ca49'
TWILIO_TOKEN = '4dfb5ddcb6ed5aa68d41fa9c8d224e35'
TWILIO_PHONE = '+19124344538' 
TARGET_PHONE = '+918056832338'

MY_EMAIL = "mpriyadharshinip9@gmail.com"
APP_PASSWORD = "htcj fcfc aypv fyrd"
TARGET_EMAIL = "priyadharshini2.iac23@gmail.com"

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/trigger_call', methods=['POST'])
def trigger_call():
    try:
        client = Client(TWILIO_SID, TWILIO_TOKEN)
        client.calls.create(twiml='<Response><Say>Emergency alert from She Shield! Priya needs help immediately.</Say></Response>', to=TARGET_PHONE, from_=TWILIO_PHONE)
        return jsonify({"status": "Success", "message": "Call Sent"})
    except Exception as e: return jsonify({"status": "Error", "message": str(e)})

@app.route('/trigger_sms', methods=['POST'])
def trigger_sms():
    data = request.get_json()
    lat = data.get('lat')
    lon = data.get('lon')
    # Dynamic Google Maps Link
    maps_link = f"https://www.google.com/maps?q={lat},{lon}"
    try:
        client = Client(TWILIO_SID, TWILIO_TOKEN)
        client.messages.create(body=f"🚨 SOS! Priya is in trouble. Track real-time location: {maps_link}", to=TARGET_PHONE, from_=TWILIO_PHONE)
        return jsonify({"status": "Success", "message": "SMS with Real Location Sent"})
    except Exception as e: return jsonify({"status": "Error", "message": str(e)})

@app.route('/trigger_email', methods=['POST'])
def trigger_email():
    try:
        msg = EmailMessage()
        msg.set_content("🚨 SheShield 360 Alert: Emergency button was pressed. Check GPS logs.")
        msg['Subject'] = "🚨 EMERGENCY ALERT"
        msg['From'] = MY_EMAIL
        msg['To'] = TARGET_EMAIL
        with smtplib.SMTP_SSL('smtp.gmail.com', 465) as smtp:
            smtp.login(MY_EMAIL, APP_PASSWORD)
            smtp.send_message(msg)
        return jsonify({"status": "Success", "message": "Email Sent"})
    except Exception as e: return jsonify({"status": "Error", "message": str(e)})

if __name__ == '__main__':
    app.run(debug=True, port=5000)