import time
from plyer import notification

# Project H: Hydration Reminder
# Logic: Infinite Loop jo har ghante notification bhejega

print("Project H: Hydration Reminder shuru ho gaya hai... 💧")
print("Main background mein chal raha hu, tum apna kaam karo.")

while True:
    # 1. Notification bhejo
    notification.notify(
        title = "Project H: Health Alert 🥤",
        message = "Bhai bohot der ho gayi, ek glass paani pi lo!",
        app_icon = None,  # Agar koi icon file (.ico) hai toh yahan path daal sakte ho
        timeout = 10      # Notification 10 second tak dikhega
    )
    
    # 2. Wait karo (Time in seconds)
    # Testing ke liye maine 10 second rakha hai.
    # Asli use ke liye: 60 * 60 = 3600 likh dena (1 Ghanta)
    time.sleep(10)