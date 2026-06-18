import os
import shutil
import logging 


def is_hidden(file_path):
    """בודק אם הקובץ מוסתר (hidden)"""
    name = os.path.basename(file_path)
    #בדיקה כללית
    if name.startswith('.'):
        return True
    #בדיקה ספציפית לווינדוס
    try:
        import ctypes
        attrs = ctypes.windll.kernel32.GetFileAttributesW(file_path)
        return attrs != -1 and (attrs & 2)
        
    except:
        return  False

def get_all_files(dir_path):
    """סורק תקיות ומחיזר רשימה של קבצים בלבד
    
    """
    try:
        all_items = os.listdir(dir_path)
        file_only = []
        for item in all_items:
            full_path = os.path.join(dir_path, item)
            if os.path.isfile(full_path)and not is_hidden(full_path):
                file_only.append(item)
        return file_only
    except Exception as e:
        print(f"Error occurred: {e}")
        return []
    
    
def get_unique_destiantion_path(target_folder,file_name):
        """מונעת דריסת קבצים על ידי הוספת מספר סידורי לשם הקובץ במידה והוא קיים."""
        base_name, extension = os.path.splitext(file_name)
        destination_path =os.path.join(target_folder, file_name)
        counter = 1
        
        while os.path.exists(destination_path):
            new_file_name = f"{base_name}_{counter}{extension}"
            destination_path = os.path.join(target_folder, new_file_name)
            counter += 1
        return destination_path
    
# def organize_files_by_extension(directory_path, files):
    
#     """מארגן קבצים לפי סיומת בתיקיות נפרדות"""
#     for file_name in files:
#         try:
#             _, extension = os.path.splitext(file_name)
#             if not extension:
#                 folder_name = "no_extension"
#             else:
#                 folder_name = f"{extension[1:].lower()}_files"
#             target_folder_path = os.path.join(directory_path, folder_name)
#             os.makedirs(target_folder_path, exist_ok=True)
            
#             source_file_path = os.path.join(directory_path, file_name)
#             destination_file_path = get_unique_destiantion_path(target_folder_path, file_name)    
            
#             shutil.move(source_file_path, destination_file_path)
#             print(f"Moved '{file_name}' to '{destination_file_path}'")
#         except Exception as file_eror:
#             print(f"Error occurred while moving '{file_name}': {file_eror}")
            
def organize_files(directory_path, files, file_mappings):
    """
    מארгנת קבצים לפי קובץ המיפוי מה-config.
    מחזירה מילון סיכום של מה שהועבר (בשביל המייל).
    """
    summary = {"success": [], "errors": []}
    
    for file_name in files:
        try:
            _, extension = os.path.splitext(file_name)
            extension = extension.lower()
            
            # שליפת שם התיקייה מתוך ה-config, אם לא קיים - נשים ב-Others
            folder_name = file_mappings.get(extension, "Others")
            
            target_folder_path = os.path.join(directory_path, folder_name)
            os.makedirs(target_folder_path, exist_ok=True)
            
            source_file_path = os.path.join(directory_path, file_name)
            destination_file_path = get_unique_destiantion_path(target_folder_path, file_name)
            
            shutil.move(source_file_path, destination_file_path)
            
            # רישום לוג רשמי (INFO)
            logging.info(f"הועבר בהצלחה: {file_name} -> {folder_name}/")
            summary["success"].append(f"{file_name} -> {folder_name}")
            
        except Exception as file_error:
            msg = f"שגיאה בטיפול בקובץ '{file_name}': {file_error}"
            logging.error(msg)
            summary["errors"].append(msg)
            
    return summary            