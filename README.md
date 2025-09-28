# 📚 Chici OS Kids – Wochenprotokoll

Chici OS Kids ist ein **kinderfreundliches ChatGPT-OS**, das Eltern hilft, die Nutzung transparent und sicher zu gestalten.  
Dieses Modul erstellt **Wochenberichte** mit Chat-Verläufen und Nutzungszeiten und kann diese automatisch **per E-Mail verschicken**.  

---

## 🚀 Installation

### 1. Repository klonen oder ZIP herunterladen
```bash
unzip chici_os_kids_allinone.zip -d ~/chici_os_kids
# oder
unzip chici_os_kids_modular.zip -d ~/chici_os_kids
cd ~/chici_os_kids
```

---

## ⚙️ Versionen

### 🔹 Variante 1 – All-in-One
- **Datei:** `chici_kids_report.py`  
- Alles in **einem Skript**: Setup, Report, E-Mail, Cronjob  
- Start:
```bash
python3 chici_kids_report.py setup   # Erstes Setup
python3 chici_kids_report.py report  # PDF erstellen
python3 chici_kids_report.py send    # Mail verschicken
```

---

### 🔹 Variante 2 – Modular
- Mehrere Skripte für **bessere Übersicht**:  
  - `setup_email_config.py` → E-Mail & Cronjob einrichten  
  - `generate_week_report.py` → Report generieren  
  - `send_weekly_email.py` → Report per Mail verschicken  
  - `install_weekly_report.sh` → Installer  

👉 Installation:
```bash
bash install_weekly_report.sh
python3 setup_email_config.py
```

👉 Nutzung:
```bash
python3 generate_week_report.py
python3 send_weekly_email.py
```

---

## 📑 Wochenberichte

- Berichte enthalten:  
  ✅ **Chat-Verläufe** (was Kinder gefragt haben)  
  ✅ **Nutzungszeiten** (Minuten pro Tag)  
  ✅ **Automatische PDF-Erstellung**  
  ✅ **E-Mail-Versand** (wöchentlich, Sonntag 18:00 Uhr per Cronjob)  

---

## 🔒 Kinderschutz

- Nur **max. 1 Stunde Lernzeit am Stück**  
- Kein Zugriff auf Spiele im Lernmodus  
- Eltern können alle Chat-Suchanfragen im Report sehen  
- Export wahlweise **täglich oder wöchentlich**  

---

## 💡 Hinweis

- SMTP-Daten (E-Mail-Server, Passwort) müssen beim Setup eingegeben werden.  
- Das Passwort wird lokal in `email_config.json` gespeichert.  
- Nur Eltern sollten Zugriff auf diese Datei haben.  

---

## ❤️ Credits

Powered by **ChatGPT** – entwickelt für **Chici OS Kids**
