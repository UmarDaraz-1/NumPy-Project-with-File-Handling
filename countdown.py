import time

def countdown(seconds):
    while seconds > 0:
        mins, secs = divmod(seconds, 60)  # Convert to minutes:seconds
        print(f"{mins:02}:{secs:02}")     # Print countdown in mm:ss format
        time.sleep(1)                     # Pause for 1 second
        seconds -= 1
    
    print("Time's up! ⏰")

# Take input
seconds = int(input("Enter time in seconds: "))
countdown(seconds)
