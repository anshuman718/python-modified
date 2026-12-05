import pyautogui
import time 
import pyperclip
# pyautogui and pyper click are python modules used to automate the graphical user interferance(GUI).

def get_message_from_clipboard():

    icon_x,icon_y = 894,1074

    pyautogui.moveTo(icon_x,icon_y)
    pyautogui.doubleClick()
    time.sleep(3)
    pyautogui.moveTo(127,453)
    pyautogui.doubleClick(127,453)
    time.sleep(3)
    pyautogui.moveTo(284,275)
    pyautogui.doubleClick(284,275)
    time.sleep(5)
    pyautogui.moveTo(321,264)
    pyautogui.doubleClick(321,264)
    time.sleep(5)
    pyautogui.moveTo(325,329)
    pyautogui.doubleClick(325,329)
    time.sleep(10)
    pyautogui.moveTo(327,265)
    pyautogui.doubleClick(327,265)
    time.sleep(10)
    pyautogui.moveTo(241,78)
    pyautogui.doubleClick(241,78)
    pyautogui.hotkey('ctrl','c')
    message = pyperclip.paste()
    return message
    # Here we have said python to use pyautogui and click at different coordinates so that various icons and files can be opened . we also need to use the built in module "time" because it takes some seconds for the file to be opened.

get_message_from_clipboard()
# After that we have copied some text from the file and pasted it to clipboard.
