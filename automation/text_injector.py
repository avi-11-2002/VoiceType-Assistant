import time
import keyboard
import pyperclip

def inject_text(text: str, restore_clipboard: bool = True) -> None:
    """Copy refined text to the clipboard and paste it into the active window"""
    if not text or not text.strip():
        return

    previous_clipboard = None
    clipboard_saved = False

    if restore_clipboard:
        try:
            previous_clipboard = pyperclip.paste()
            clipboard_saved = True
        except pyperclip.PyperclipException:
            pass

    pyperclip.copy(text)
    time.sleep(0.05)
    keyboard.send("ctrl+v")

    if restore_clipboard and clipboard_saved:
        time.sleep(0.5)
        try:
            pyperclip.copy(previous_clipboard)
        except pyperclip.PyperclipException:
            pass
