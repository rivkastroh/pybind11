import os
import sys
from pathlib import Path
import time

# אם תריצו מהשורש, הוסיפו את תיקיית הבילד (Debug/Release) ל-PYTHONPATH בזמן ריצה
# אפשר למחוק את שלוש השורות הבאות אם תעתיקו את mymath.pyd ליד app.py
build_dir = Path(__file__).parent / "build" / "Debug"
if build_dir.exists():
    sys.path.insert(0, str(build_dir))

# הדפסת מידע על התהליך הנוכחי לצורך Attach
pid = os.getpid()
print(f"מזהה התהליך (PID): {pid}")
print(f"קובץ הרצה: {sys.executable}")
print(f"נתיב עבודה: {os.getcwd()}")

# הדפסת נתיב ה-PYTHONPATH לבדיקה
print(f"PYTHONPATH: {sys.path}")
print("\nממתין 8 שניות להתחברות מדבג...")
print("1. לחץ F5 על 'C++: Attach to Python process'")
print(f"2. בחר את התהליך python.exe עם PID= {pid}")
print("3. המתן שיתחבר המדבג")
time.sleep(8)  # זמן לחיבור המדבג

import mymath
print(f"mymath.__file__ = {mymath.__file__}")

res = mymath.add(4, 3)  # ה-C++ ידפיס ויחזיר
