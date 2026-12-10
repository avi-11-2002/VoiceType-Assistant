import time
import keyboard
import pyperclip

def inject_text(text: str, restore_clipboard: bool = True) -> None:
    """Copy refined text to the clipboard and paste it into the active window"""
    if not text or not text.strip():
        return

    previous_clipboard = None
    if restore_clipboard:
        try:
            previous_clipboard = pyperclip.paste()
        except pyperclip.PyperclipException:
            previous_clipboard = None

    pyperclip.copy(text)
    time.sleep(0.05)
    keyboard.send("ctrl+v")

    if restore_clipboard and previous_clipboard is None:
        time.sleep(0.1)
        try:
            pyperclip.copy(previous_clipboard)
        except pyperclip.PyperclipException:
            pass

if __name__ == "__main__":
    time.sleep(2)  
    inject_text("Hello from VoiceType!")