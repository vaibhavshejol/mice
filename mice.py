# import time
# import pyautogui
# import random
# import sys

# pyautogui.FAILSAFE = True 

# def switch_screen():
#     max_switches = random.randint(1, 5) 
#     pyautogui.keyDown('alt')

#     for _ in range(1,max_switches):
#         pyautogui.press('tab')

#         pyautogui.keyUp('alt')

#         def wiggle_mouse():
#             max_wiggles = random.randint(4, 9)
#             for _ in range(1, max_wiggles):
#                coords = get_random_coords()
#                pyautogui.moveTo(
#                    x=coords[0],
#                    y=coords[1],
#                    duration= 5
#                )
#                time.sleep(10)

#     def get_random_coords() -> []:
#         screen = pyautogui.size()
#         width = screen[0]
#         height = screen[1]

#         return[
#             random.randint(100, width-200),
#             random.randint(100, height-200)
#         ]
    
#     if __name__ == "__main__":
#         print('Press Ctrl+C to stop the script.')
#         try:
#             while True:
#                 switch_screen()
#                 wiggle_mouse()
#                 sys.stdout.flush()
#         except KeyboardInterrupt:
#             print("\n")

#=========================================================================

# import time
# import pyautogui
# import random
# import sys

# pyautogui.FAILSAFE = True

# def get_random_coords():
#     screen = pyautogui.size()
#     width = screen[0]
#     height = screen[1]
#     return [
#         random.randint(100, width - 200),
#         random.randint(100, height - 200)
#     ]

# def switch_screen():
#     max_switches = random.randint(1, 5)
#     pyautogui.keyDown('alt')
#     for _ in range(max_switches):
#         pyautogui.press('tab')
#         time.sleep(0.5)
#     pyautogui.keyUp('alt')

# def wiggle_mouse():
#     max_wiggles = random.randint(4, 9)
#     for _ in range(max_wiggles):
#         coords = get_random_coords()
#         pyautogui.moveTo(
#             x=coords[0],
#             y=coords[1],
#             duration=5
#         )
#         time.sleep(10)

# if __name__ == "__main__":
#     print('Press Ctrl+C to stop the script.')
#     try:
#         while True:
#             switch_screen()
#             wiggle_mouse()
#             sys.stdout.flush()
#     except KeyboardInterrupt:
#         print("\nStopped by user.")

#=========================================================================

import time
import pyautogui
import random
import sys

pyautogui.FAILSAFE = True

def get_random_coords():
    screen = pyautogui.size()
    width = screen[0]
    height = screen[1]
    return [
        random.randint(100, width - 200),
        random.randint(100, height - 200)
    ]

def switch_screen():
    max_switches = random.randint(1, 9)
    pyautogui.keyDown('alt')
    for _ in range(max_switches):
        pyautogui.press('tab')
        time.sleep(0.5)
    pyautogui.keyUp('alt')

def random_scroll():
    # Randomly choose to scroll up or down
    scroll_direction = random.choice([-1, 1])  # -1 for down, 1 for up
    scroll_amount = random.randint(3, 15)  # Number of scroll steps
    pyautogui.scroll(scroll_direction * scroll_amount)
    time.sleep(2)  # Short pause after scrolling

def wiggle_mouse():
    max_wiggles = random.randint(2, 5)
    for _ in range(max_wiggles):
        coords = get_random_coords()
        pyautogui.moveTo(
            x=coords[0],
            y=coords[1],
            duration=5
        )
        # Add random scrolling during mouse movement
        if random.random() > 0.7:  # 30% chance to scroll during movement
            random_scroll()
        time.sleep(10)

if __name__ == "__main__":
    print('Press Ctrl+C to stop the script.')
    try:
        while True:
            switch_screen()
            wiggle_mouse()
            # Add random scrolling after mouse movement
            if random.random() > 0.5:  # 50% chance to scroll after movement
                random_scroll()
            sys.stdout.flush()
    except KeyboardInterrupt:
        print("\nStopped by user.")