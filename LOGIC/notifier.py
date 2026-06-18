
import logging
import os  
import smtplib
from email.mime.text import MIMEText
import logging
def send_summary_email(email_settings, summary_data):
    """שולחת מייל סיכום של הקבצים שארוגנו."""
    sender = email_settings.get("sender_email")
    receiver = email_settings.get("receiver_email")
    
    # בניית גוף המייל מהסיכום
    body = "=== דווח סיכום ארגון קבצים ===\n\n"
    body += f"קבצים שהועברו בהצלחה ({len(summary_data['success'])}):\n"
    body += "\n".join(summary_data["success"]) or "אין קבצים שהועברו"
    
    if summary_data["errors"]:
        body += f"\n\nשגיאות שהתרחשו ({len(summary_data['errors'])}):\n"
        body += "\n".join(summary_data["errors"])

    msg = MIMEText(body, _charset="utf-8")
    msg["Subject"] = "אוטומציית קבצים - הדוח מוכן!"
    msg["From"] = sender
    msg["To"] = receiver

    try:
        # התחברות לשרת ה-SMTP
        with smtplib.SMTP(email_settings["smtp_server"], email_settings["smtp_port"]) as server:
            server.starttls() # הצפנת קשר רשת תקינה לעבודה מול Gmail
            
            # הערה: עבור Gmail נדרש להשתמש ב-App Password (סיסמה ייעודית לאפליקציות) ולא בסיסמה הרגילה
            # בשלב זה נשים את זה בתוך תנאי כדי שלא יקרוס אם לא הגדרת סיסמה
            password = os.environ.get("EMAIL_APP_PASSWORD", "YOUR_APP_PASSWORD")
            
            if password != "YOUR_APP_PASSWORD":
                server.login(sender, password)
                server.sendmail(sender, receiver, msg.as_string())
                logging.info("מייל סיכום נשלח בהצלחה!")
            else:
                logging.warning("המייל לא נשלח - לא הוגדרה סיסמת App Password תקנית.")
    except Exception as e:
        logging.error(f"נכשלה שליחת המייל: {e}")