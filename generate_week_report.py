import os, datetime
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer, Image
from reportlab.lib.styles import getSampleStyleSheet

BASE_DIR = os.path.expanduser("~/chici_os_kids")
LOG_CHAT = os.path.join(BASE_DIR, "kids_chat.log")
LOG_USAGE = os.path.join(BASE_DIR, "kids_usage.log")
OUTPUT_DIR = os.path.join(BASE_DIR, "protokolle/wochenberichte")
LOGO_PATH = os.path.join(BASE_DIR, "static/logo.png")

def generate_week_report():
    today = datetime.date.today()
    week_number = today.isocalendar()[1]
    filename = f"chici_protokoll_{today.year}_Week{week_number}.pdf"
    filepath = os.path.join(OUTPUT_DIR, filename)
    os.makedirs(OUTPUT_DIR, exist_ok=True)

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

if __name__ == "__main__":
    print("✅ Report gespeichert:", generate_week_report())
