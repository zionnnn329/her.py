import ctypes
import time

lyrics = [
    ("HER - Chase Atlantic", "I could live forever and a day with her"),
    ("HER - Chase Atlantic", "I don't want to live it if it ain't with her"),
    ("HER - Chase Atlantic", "I could go up out to outer space with her"),
    ("HER - Chase Atlantic", "All I need is one more day with her"),
    ("HER - Chase Atlantic", "Ooh, she's always been running from love"),
    ("HER - Chase Atlantic", "'Cause daddy didn't give her enough"),
    ("HER - Chase Atlantic", "But I can make the pain better"),
    ("HER - Chase Atlantic", "All I need is one more day with her"),
]

for title, message in lyrics:
    ctypes.windll.user32.MessageBoxW(
        0,
        message,
        title,
        0x40  # Information icon
    )
    time.sleep(0.2)