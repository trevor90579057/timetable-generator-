import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import json
import os
from datetime import datetime
from auth import USERS

NOTIF_DB_FILE = 'notifications.json'

def load_notifs():
    if os.path.exists(NOTIF_DB_FILE):
        with open(NOTIF_DB_FILE, 'r') as f:
            return json.load(f)
    return []

def save_notifs(notifs):
    with open(NOTIF_DB_FILE, 'w') as f:
        json.dump(notifs, f, indent=2)

def send_email(to_email, subject, body, sender_email='noreply@patta.edu', sender_pass='demo_pass'):
    """Send email notification (demo with print for now)."""
    print(f"[EMAIL SENT] To: {to_email}")
    print(f"Subject: {subject}")
    print(f"Body: {body}")
    print("---")
    # Real SMTP:
    # msg = MIMEMultipart()
    # msg['From'] = sender_email
    # msg['To'] = to_email
    # msg['Subject'] = subject
    # msg.attach(MIMEText(body, 'plain'))
    # server = smtplib.SMTP('smtp.gmail.com', 587)
    # server.starttls()
    # server.login(sender_email, sender_pass)
    # server.send_message(msg)
    # server.quit()

def notify_timetable_generated(tt_id, semester):
    """Notify all users on new TT generated."""
    users = [u for u in USERS.values() if u.get('email')]
    subject = f"New Timetable Published - Semester {semester}"
    body = f"A new timetable (ID: {tt_id}) has been published for semester {semester}. Login to view."
    for user in users:
        send_email(user['email'], subject, body)

def notify_schedule_change(tt_id, change_type='updated'):
    """Notify on schedule changes."""
    users = [u for u in USERS.values() if u.get('email')]
    subject = f"Schedule {change_type.title()} Notification"
    body = f"The timetable {tt_id} has been {change_type}. Please check for updates."
    for user in users:
        send_email(user['email'], subject, body)

def add_alert(username, message, alert_type='info'):
    """Add in-app alert for user."""
    notifs = load_notifs()
    notif = {
        'username': username,
        'message': message,
        'type': alert_type,
        'timestamp': datetime.now().isoformat()
    }
    notifs.append(notif)
    save_notifs(notifs)

def get_user_alerts(username):
    """Get user's alerts."""
    notifs = load_notifs()
    return [n for n in notifs if n['username'] == username][-10:]  # Last 10

# Integrate with timetables_db
# Call notify_timetable_generated after publish_timetable

