import pyperclip
import time
import random
from pynput import keyboard
from pynput.keyboard import Controller, Key

saved_text = ""
kb = Controller()

def on_copy():
    global saved_text
    time.sleep(0.1)
    try:
        saved_text = pyperclip.paste()
        print(f"Сохранён текст: {saved_text}")
    except Exception as e:
        print(f"[Ошибка копирования]: {e}")


def on_paste():
    if saved_text:
        time.sleep(0.1)
        for char in saved_text:
            kb.press(char)
            kb.release(char)
            time.sleep(random.uniform(0.07, 0.17))


pressed_keys = set()


def on_press(key):
    try:
        pressed_keys.add(key)
        if Key.cmd in pressed_keys and key == keyboard.KeyCode.from_char("c"):
            on_copy()
        elif Key.cmd in pressed_keys and key == keyboard.KeyCode.from_char("d"):
            on_paste()
    except Exception as e:
        print(f"[Ошибка в on_press]: {e}")


def on_release(key):
    if key in pressed_keys:
        pressed_keys.remove(key)


with keyboard.Listener(on_press=on_press, on_release=on_release) as listener:
    print("Скрипт запущен! Cmd+C — скопировать, Cmd+D — вставить с задержкой")
    listener.join()