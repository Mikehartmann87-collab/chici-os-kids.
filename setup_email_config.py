import os, json, getpass, subprocess

BASE_DIR = os.path.expanduser("~/chici_os_kids")
CONFIG_FILE = os.path.join(BASE_DIR, "email_config.json")

def setup():
    os.makedirs(BASE_DIR, exist_ok=True)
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

    cronjob = f"0 18 * * SUN python3 {BASE_DIR}/send_weekly_email.py"
    subprocess.run(f'(crontab -l 2>/dev/null; echo "{cronjob}") | crontab -', shell=True)
    print("✅ Setup abgeschlossen!")

if __name__ == "__main__":
    setup()
