import keyboard
import time

print("Spacebar spammer starting in 3 seconds...")
print("Press ESC to stop")
time.sleep(3)

print("Spamming spacebar now!")

try:
    while True:
        if keyboard.is_pressed('esc'):
            break
        keyboard.press_and_release('space')
        time.sleep(.3)  # 10 presses per second
except Exception as e:
    print(f"Error: {e}")
 
print("\nSpacebar spammer stopped!")                                    