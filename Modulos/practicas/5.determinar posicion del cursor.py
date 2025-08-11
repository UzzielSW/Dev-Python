import pyautogui, time

while True:
    pos = pyautogui.position()
    time.sleep(1.2)
    print(pos)