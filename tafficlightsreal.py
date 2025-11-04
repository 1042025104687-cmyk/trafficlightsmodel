import time

# Global variables to maintain state
states = ["red", "red+amber", "green", "amber"]
current_state_index = 0
running = False

def get_current_state():
    return states[current_state_index]

def next_state():
    global current_state_index
    current_state_index = (current_state_index + 1) % len(states)
    return get_current_state()
# trafficlight run function
def run_cycle(duration_per_state=3):
    global running
    running = True
    for state in states:
        if not running:
            break
        print(f"Traffic light is: {state}")
        time.sleep(duration_per_state)
        next_state()
# trafficlight stop function
def stop():
    global running
    running = False
    print("Traffic light stopped")
# trafficlight reset function
def reset():
    global current_state_index
    current_state_index = 0

# usage of script
print(f"Current state: {get_current_state()}")
print(f"Next state: {next_state()}")
print(f"To use crossing signals type stop")



run_cycle(duration_per_state=2)
