import time

from plyer import notification

while True:
    notification.notify(
        title="Please drink some water!",
        message="You need to drink some water",
        timeout=5  # Optional: explicitly set display duration
    )
    time.sleep(60*60)