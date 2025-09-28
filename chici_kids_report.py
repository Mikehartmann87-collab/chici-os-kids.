import os, datetime, json, smtplib, ssl, getpass
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.mime.application import MIMEApplication
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer, Image
from reportlab.lib.styles import getSampleStyleSheet
import subprocess

BASE_DIR = os.path.expanduser("~/chici_os_kids")
LOG_CHAT = os.path.join(BASE_DIR, "kids_chat.log")
LOG_USAGE = os.path.join(BASE_DIR, "kids_usage.log")
OUTPUT_DIR = os.path.join(BASE_DIR, "protokolle/wochenberichte")
LOGO_PATH = os.path.join(BASE_DIR, "static/logo.png")
CONFIG_FILE = os.path.join(BASE_DIR, "email_config.json")

def setup():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    os.makedirs(os.path.dirname(LOGO_PATH), exist_ok=True)
    if not os.path.exists(LOG_CHAT): open(LOG_CHAT, "w").close()
    if not os.path.exists(LOG_USAGE): open(LOG_USAGE, "w").close()

    print("📧 Chici OS Kids – E-Mail Setup")
    smtp_server = input("SMTP Server (z.B. smtp.gmail.com): ")
    smtp_port = int(input("SMTP Port (z.B. 587): "))
    smtp_user = input("SMTP Benutzer (meist E-Mail-Adresse): ")
    smtp_pass = getpass.getpass("SMTP Passwort (unsichtbar): ")
    recipients = input("Empfänger-E-Mails (Komma-getrennt): ").split(",")

    mail_text = input("Standard Mailtext (Enter für Standard): ")
    if not mail_text:
        mail_text = "Im Anhang finden Sie das Chici OS Kids Wochenprotokoll."

    config = {
        "smtp_server": smtp_server,
        "smtp_port": smtp_port,
        "smtp_user": smtp_user,
        "smtp_pass": smtp_pass,
        "recipients": [r.strip() for r in recipients],
        "mail_text": mail_text
    }

    with open(CONFIG_FILE, "w") as f:
        json.dump(config, f, indent=4)

    cronjob = f"0 18 * * SUN python3 {os.path.abspath(__file__)} send"
    subprocess.run(f'(crontab -l 2>/dev/null; echo "{cronjob}") | crontab -', shell=True)

    print("✅ Setup abgeschlossen!")

def generate_week_report():
    today = datetime.date.today()
    week_number = today.isocalendar()[1]
    filename = f"chici_protokoll_{today.year}_Week{week_number}.pdf"
    filepath = os.path.join(OUTPUT_DIR, filename)

    doc = SimpleDocTemplate(filepath, pagesize=A4)
    story = []
    styles = getSampleStyleSheet()

    if os.path.exists(LOGO_PATH):
        story.append(Image(LOGO_PATH, width=80, height=80))
    story.append(Paragraph("<b>Chici OS Kids – Wochenprotokoll</b>", styles["Title"]))
    story.append(Spacer(1, 20))

    if os.path.exists(LOG_USAGE):
        with open(LOG_USAGE, "r") as f:
            usage_data = [line.strip().split(",") for line in f.readlines()]
        if usage_data:
            data = [["Datum", "Nutzungszeit (Minuten)"]] + usage_data
            t = Table(data, colWidths=[200, 200])
            t.setStyle(TableStyle([
                ("BACKGROUND", (0, 0), (-1, 0), colors.lightblue),
                ("GRID", (0, 0), (-1, -1), 1, colors.black)
            ]))
            story.append(Paragraph("📊 Tagesnutzung", styles["Heading2"]))
            story.append(t)
            story.append(Spacer(1, 20))

    if os.path.exists(LOG_CHAT):
        with open(LOG_CHAT, "r") as f:
            chat_data = [line.strip().split(";", 1) for line in f.readlines()]
        if chat_data:
            data = [["Zeit", "Frage/Antwort"]] + chat_data
            t = Table(data, colWidths=[120, 380])
            t.setStyle(TableStyle([
                ("BACKGROUND", (0, 0), (-1, 0), colors.lightgrey),
                ("GRID", (0, 0), (-1, -1), 0.5, colors.black),
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
            ]))
            story.append(Paragraph("💬 Chat-Protokoll", styles["Heading2"]))
            story.append(t)

    story.append(Spacer(1, 40))
    story.append(Paragraph("<i>powered by ChatGPT – Chici OS</i>", styles["Normal"]))
    doc.build(story)
    return filepath

def send_email():
    if not os.path.exists(CONFIG_FILE):
        print("❌ Keine Konfiguration. Bitte zuerst mit 'setup' starten.")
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
    import sys
    if len(sys.argv) < 2:
        print("⚙️ Nutzung: python3 chici_kids_report.py [setup|report|send]")
    elif sys.argv[1] == "setup":
        setup()
    elif sys.argv[1] == "report":
        print("✅ Report gespeichert:", generate_week_report())
    elif sys.argv[1] == "send":
        send_email()
