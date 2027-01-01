import time # The time module gives us functions related to time.
            # We use it for: Getting the current time Waiting for some seconds
def digital_clock():
    try:                                                           # try is used for exception handling. It means: "Try running this code. If a particular error/event happens, handle it." Here we want to handle Ctrl + C
        while True:
            current_time = time.strftime("%H:%M:%S")               # strftime() converts the current time into the format we want.
            print(f"\rCurrent time : {current_time}" , end="")     # \r means carriage return. It moves the cursor back to the beginning of the same line.
            time.sleep(2)                                          #So instead of continuously creating: Current time : 11:27:01 Current time : 11:27:03 Current time : 11:27:05 we overwrite the same line.
    except KeyboardInterrupt:                                      #Jab tum Ctrl+C press karte ho, Python ek special interruption generate karta hai: KeyboardInterrupt Ye basically Python ko bolta hai:
        print("\nClock stopped.")                                  #Jab tum Ctrl+C press karte ho, Python ek special interruption generate karta hai: KeyboardInterrupt Ye basically Python ko bolta hai:


print("Digital Clock Started. Press Ctrl+C to stop.")
digital_clock()