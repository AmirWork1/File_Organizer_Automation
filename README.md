# File Organizer Automation

## Overview
File Organizer Automation is a Python-based application that automatically organizes files in a directory by categorizing them based on their file extensions. The system scans for files, moves them into organized folders, prevents file overwriting, and sends a summary email notification of all organized files.

## Features
- **Automatic File Organization**: Categorizes files by extension (Documents, Images, Videos, Music, Archives)
- **Hidden File Detection**: Ignores hidden files and system files during scanning
- **Collision Prevention**: Avoids overwriting existing files by adding sequential numbers to duplicates
- **Email Notifications**: Sends detailed summary emails with success and error reports
- **Configurable Settings**: Uses JSON configuration for directories and file mappings
- **CLI Support**: Accepts custom directory paths as command-line arguments
- **Comprehensive Logging**: Maintains detailed logs both in file and console output

## Project Structure
```
File_Organizer_Automation/
├── main.py                 # Main application entry point
├── config.json            # Configuration file (directories, email, file mappings)
├── file_organizer.log     # Application log file
├── LOGIC/
│   ├── file_manager.py    # File handling and organization logic
│   ├── notifier.py        # Email notification functionality
│   └── init.py            # Module initialization
├── txt.txt                # Text file (example)
└── README.md              # This file
```

## Installation

### Prerequisites
- Python 3.7 or higher
- Required Python libraries:
  - `smtplib` (built-in)
  - `email` (built-in)
  - `json` (built-in)
  - `logging` (built-in)
  - `os` (built-in)
  - `shutil` (built-in)

### Setup Steps
1. Clone or download the project
2. Navigate to the project directory
3. Install any additional dependencies (if needed):
   ```bash
   pip install -r requirements.txt
   ```

## Configuration

### config.json
Edit `config.json` to customize your settings:

```json
{
  "default_directory": "C:\\Users\\User\\Downloads",
  "email_settings": {
    "sender_email": "your-email@gmail.com",
    "receiver_email": "recipient@example.com",
    "smtp_server": "smtp.gmail.com",
    "smtp_port": 587
  },
  "file_mappings": {
    ".pdf": "Documents",
    ".docx": "Documents",
    ".txt": "Documents",
    ".jpg": "Images",
    ".png": "Images",
    ".jpeg": "Images",
    ".mp4": "Videos",
    ".mp3": "Music",
    ".zip": "Archives",
    ".rar": "Archives"
  }
}
```

### Email Setup (Gmail)
To enable email notifications:
1. Create an [App Password](https://support.google.com/accounts/answer/185833) in your Google Account
2. Set the environment variable: `EMAIL_APP_PASSWORD`
   - Windows (PowerShell): `$env:EMAIL_APP_PASSWORD = "your-app-password"`
   - Windows (CMD): `set EMAIL_APP_PASSWORD=your-app-password`
   - Linux/Mac: `export EMAIL_APP_PASSWORD="your-app-password"`

## Usage

### Basic Usage
Run the application with the default directory from config.json:
```bash
python main.py
```

### With Custom Directory
Specify a custom directory to organize:
```bash
python main.py "C:\path\to\your\directory"
```

### Example
```bash
python main.py "C:\Users\User\Downloads"
```

## Features in Detail

### File Manager (file_manager.py)
- `get_all_files(dir_path)`: Scans and returns visible files only
- `is_hidden(file_path)`: Detects hidden files on Windows and Unix systems
- `get_unique_destination_path(target_folder, file_name)`: Prevents file collisions by adding sequential numbers

### Notifier (notifier.py)
- `send_summary_email(email_settings, summary_data)`: Sends organized file summary via SMTP
- Handles SSL/TLS encryption for secure connections
- Supports Gmail's App Password authentication

## Logging
Application logs are stored in `file_organizer.log` with the following information:
- Timestamp
- Log level (INFO, ERROR, WARNING)
- Detailed messages about file operations

Example log output:
```
2026-06-18 10:30:45,123 [INFO] === [START] ===
2026-06-18 10:30:45,124 [INFO] using the default directory: C:\Users\User\Downloads
2026-06-18 10:30:45,125 [INFO] Files organized successfully
```

## Error Handling
The application handles various error scenarios:
- Missing or invalid `config.json` file
- Invalid or non-existent directory path
- Email sending failures
- File permission issues

All errors are logged with detailed information for troubleshooting.

## License
This project is provided as-is for personal use.

---

# אוטומציית ארגון קבצים

## סקירה כללית
אוטומציית ארגון קבצים היא אפליקציה מבוססת Python המארגנת קבצים בתיקייה באופן אוטומטי על ידי סיווג לפי סוג הקובץ. המערכת סורקת קבצים, מעבירה אותם לתיקיות מארגנות, מונעת דריסת קבצים, ושולחת דוח סיכום בדוא"ל על כל הקבצים שארוגנו.

## תכונות
- **ארגון אוטומטי של קבצים**: סיווג קבצים לפי סיומת (מסמכים, תמונות, וידאו, מוזיקה, ארכיבים)
- **זיהוי קבצים מוסתרים**: התעלמות מקבצים מוסתרים וקבצי מערכת בעת הסריקה
- **מניעת דריסה**: הימנעות מדריסת קבצים קיימים על ידי הוספת מספרים סדרתיים לעותקים כפולים
- **הודעות דוא"ל**: שליחת דוחות סיכום מפורטים עם דוחות הצלחה וחוסר מוצלחות
- **הגדרות ניתנות להתאמה**: שימוש בקובץ JSON עבור תיקיות ומיפויי קבצים
- **תמיכה בממשק שורת פקודה**: קבלת נתיבי תיקייה מותאמים כארגומנטים בשורת הפקודה
- **רישום מפורט**: שמירת רישומים מדויקים הן בקובץ והן בפלט קונסולה

## מבנה הפרויקט
```
File_Organizer_Automation/
├── main.py                 # נקודת הכניסה הראשית של האפליקציה
├── config.json            # קובץ הגדרות (תיקיות, דוא"ל, מיפויי קבצים)
├── file_organizer.log     # קובץ יומן של האפליקציה
├── LOGIC/
│   ├── file_manager.py    # לוגיקת טיפול וארגון בקבצים
│   ├── notifier.py        # פונקציונליות הודעות דוא"ל
│   └── init.py            # אתחול המודול
├── txt.txt                # קובץ טקסט (דוגמה)
└── README.md              # קובץ זה
```

## התקנה

### דרישות מוקדמות
- Python 3.7 ומעלה
- ספריות Python נדרשות:
  - `smtplib` (מובנה)
  - `email` (מובנה)
  - `json` (מובנה)
  - `logging` (מובנה)
  - `os` (מובנה)
  - `shutil` (מובנה)

### שלבי התקנה
1. שיבוט או הורדת הפרויקט
2. ניווט לתיקיית הפרויקט
3. התקנת תלויות נוספות (במידת הצורך):
   ```bash
   pip install -r requirements.txt
   ```

## הגדרות

### config.json
ערוך את `config.json` כדי להתאים את הגדרותיך:

```json
{
  "default_directory": "C:\\Users\\User\\Downloads",
  "email_settings": {
    "sender_email": "your-email@gmail.com",
    "receiver_email": "recipient@example.com",
    "smtp_server": "smtp.gmail.com",
    "smtp_port": 587
  },
  "file_mappings": {
    ".pdf": "Documents",
    ".docx": "Documents",
    ".txt": "Documents",
    ".jpg": "Images",
    ".png": "Images",
    ".jpeg": "Images",
    ".mp4": "Videos",
    ".mp3": "Music",
    ".zip": "Archives",
    ".rar": "Archives"
  }
}
```

### הגדרות דוא"ל (Gmail)
כדי להפעיל הודעות דוא"ל:
1. צור [סיסמת App Password](https://support.google.com/accounts/answer/185833) בחשבון Google שלך
2. הגדר את משתנה הסביבה: `EMAIL_APP_PASSWORD`
   - Windows (PowerShell): `$env:EMAIL_APP_PASSWORD = "your-app-password"`
   - Windows (CMD): `set EMAIL_APP_PASSWORD=your-app-password`
   - Linux/Mac: `export EMAIL_APP_PASSWORD="your-app-password"`

## שימוש

### שימוש בסיסי
הרץ את האפליקציה עם התיקייה ברירת המחדל מ-config.json:
```bash
python main.py
```

### עם תיקייה מותאמת
ציין תיקייה מותאמת לארגון:
```bash
python main.py "C:\path\to\your\directory"
```

### דוגמה
```bash
python main.py "C:\Users\User\Downloads"
```

## פרטים נוספים

### מנהל הקבצים (file_manager.py)
- `get_all_files(dir_path)`: סורק מחזיר קבצים גלויים בלבד
- `is_hidden(file_path)`: מזהה קבצים מוסתרים במערכות Windows ו-Unix
- `get_unique_destination_path(target_folder, file_name)`: מונע התנגשויות קבצים על ידי הוספת מספרים סדרתיים

### מודיע (notifier.py)
- `send_summary_email(email_settings, summary_data)`: שולח סיכום קבצים מארוגנים דרך SMTP
- מטפל בהצפנת SSL/TLS לחיבורים מאובטחים
- תומך באימות App Password של Gmail

## רישום (Logging)
יומני היישום מאוחסנים ב-`file_organizer.log` עם המידע הבא:
- חותמת זמן
- רמת רישום (INFO, ERROR, WARNING)
- הודעות מפורטות על פעולות קבצים

דוגמת פלט של רישום:
```
2026-06-18 10:30:45,123 [INFO] === [START] ===
2026-06-18 10:30:45,124 [INFO] using the default directory: C:\Users\User\Downloads
2026-06-18 10:30:45,125 [INFO] Files organized successfully
```

## טיפול בשגיאות
האפליקציה מטפלת בתרחישי שגיאה שונים:
- קובץ `config.json` חסר או לא תקין
- נתיב תיקייה לא תקין או לא קיים
- כשלים בשליחת דוא"ל
- בעיות בהרשאות קבצים

כל השגיאות נרשמות עם מידע מפורט לצורך פתרון בעיות.

## רישיון
פרויקט זה מסופק כפי שהוא לשימוש אישי בלבד.
