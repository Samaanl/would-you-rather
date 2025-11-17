import pyautogui
import time

print("Starting in 5 seconds...")
print("Click on the window you want to auto-scroll.")
print("Press CTRL+C in this terminal to stop the script.")
time.sleep(5)

# --- Settings you can change ---

# Pixels to scroll each step (negative is down, positive is up)
scroll_amount = 100  

# How many pixels to "wiggle" the mouse left and right
mouse_wiggle_x = 20  

# How many [move + scroll] steps to take in one direction
steps_per_direction = 1 

# How fast to run (seconds between each step)
time_between_steps = 0.1

# ---------------------------------

try:
    while True:

            pyautogui.moveRel(mouse_wiggle_x, 0, duration=0.1) 
            pyautogui.scroll(-scroll_amount) # Scroll down
            # time.sleep(time_between_steps)
            
            # Move left, then scroll down
            pyautogui.moveRel(-mouse_wiggle_x, 0, duration=0.1)
            pyautogui.scroll(-scroll_amount) # Scroll down
            # time.sleep(time_between_steps)



        # print("Scrolling and wiggling DOWN...")
        # Loop to scroll DOWN
        # for _ in range(steps_per_direction):
        #     # Move right, then scroll down
        #     pyautogui.moveRel(mouse_wiggle_x, 0, duration=0.1) 
        #     pyautogui.scroll(-scroll_amount) # Scroll down
        #     time.sleep(time_between_steps)
            
        #     # Move left, then scroll down
        #     pyautogui.moveRel(-mouse_wiggle_x, 0, duration=0.1)
        #     pyautogui.scroll(-scroll_amount) # Scroll down
        #     time.sleep(time_between_steps)

        # print("Scrolling and wiggling UP...")
        # # Loop to scroll UP
        # for _ in range(steps_per_direction):
        #     # Move right, then scroll up
        #     pyautogui.moveRel(mouse_wiggle_x, 0, duration=0.1)
        #     pyautogui.scroll(scroll_amount) # Scroll up
        #     time.sleep(time_between_steps)
            
        #     # Move left, then scroll up
        #     pyautogui.moveRel(-mouse_wiggle_x, 0, duration=0.1)
        #     pyautogui.scroll(scroll_amount) # Scroll up
        #     time.sleep(time_between_steps)

except KeyboardInterrupt:
    print("\nAuto-scroller stopped by user.")