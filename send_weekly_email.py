import os, json, smtplib, ssl
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.mime.application import MIMEApplication
from generate_week_report import generate_week_report

BASE_DIR = os.path.expanduser("~/chici_os_kids")
CONFIG_FILE = os.path.join(BASE_DIR, "email_config.json")

def send_email():
    if not os.path.exists(CONFIG_FILE):
        print("❌ Keine Konfiguration. Bitte zuerst setup_email_config.py starten.")
        return

    with open(CONFIG_FILE, "r") as f:
        config = json.load(f)

    report_file = generate_week_report()
    msg = MIMEMultipart()
    msg["From"] = config["smtp_user"]
    msg["To"] = ", ".join(config["recipients"])
    msg["Subject"] = "📑 Chici OS Kids Wochenprotokoll"
    msg.attach(MIMEText(config["mail_text"], "plain"))

    with open(report_file, "rb") as f:
        part = MIMEApplication(f.read(), Name=os.path.basename(report_file))
    part["Content-Disposition"] = f'attachment; filename="{os.path.basename(report_file)}"'
    msg.attach(part)

    context = ssl.create_default_context()
    with smtplib.SMTP(config["smtp_server"], config["smtp_port"]) as server:
        server.starttls(context=context)
        server.login(config["smtp_user"], config["smtp_pass"])
        server.sendmail(config["smtp_user"], config["recipients"], msg.as_string())

    print("✅ Wochenprotokoll verschickt:", ", ".join(config["recipients"]))

if __name__ == "__main__":
    send_email()
