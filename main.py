import os
import sys
import json
import logging
from LOGIC.file_manager import get_all_files, organize_files
from LOGIC.notifier import send_summary_email

# 1. הגדרת מערכת הלוגים (כותב גם לקובץ וגם מציג במסך)
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s [%(levelname)s] %(message)s',
    handlers=[
        logging.FileHandler("file_organizer.log", encoding="utf-8"),
        logging.StreamHandler(sys.stdout) # מציג גם בטרמינל בלייב
    ]
)

def load_config():
    """טוענת את קובץ ההגדרות החיצוני."""
    try:
        with open("config.json", "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception as e:
        logging.error(f"אthe are no config.json: {e}")
        sys.exit(1)

def main():
    logging.info("=== [START] ===")
    
    # טעינת הגדרות ה-JSON
    config = load_config()
    
    # 2. בדיקת ארגומנטים משורת הפקודה (CLI)
    # sys.argv[0] זה שם הקובץ, sys.argv[1] זה הארגומנט הראשון שהמשתמש מקליד
    if len(sys.argv) > 1:
        target_dir = sys.argv[1]
        logging.info(f"use the directory: {target_dir}")
    else:
        target_dir = config.get("default_directory")
        logging.info(f"using the default directory: {target_dir}")
        
    if not os.path.exists(target_dir):
        logging.error(f"הנתיב המבוקש לא קיים במחשב: {target_dir}")
        return

    # שלב 1: סריקת קבצים גלויים בלבד
    files_to_organize = get_all_files(target_dir)
    
    if not files_to_organize:
        logging.info("no files to organize. Exiting.")
        return
        
    logging.info(f" {len(files_to_organize)}  files found for organization.")
    
    # שלב 2: ארגון קבצים על בסיס מפות ה-config
    run_summary = organize_files(target_dir, files_to_organize, config.get("file_mappings", {}))
    
    # שלב 3: שליחת מייל סיכום
    send_summary_email(config.get("email_settings", {}), run_summary)
    
    logging.info("=== [END]  ===")

if __name__ == "__main__":
    main()