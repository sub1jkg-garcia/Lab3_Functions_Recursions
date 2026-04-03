# Exercise 1---------------------------------------------------------------------------------------------------------------------------------

import functools

def audit_log(func):
    """Decorator that logs the start and completion of authorization."""
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        print("Authorization Started")
        result = func(*args, **kwargs)
        print("Authorization Completed")
        return result
    return wrapper

def compute_access_level(control_num, favorite_artist):
    """Calculates access level: (CONTROL_NUM * 3) + len(FAVORITE_ARTIST)"""
    return control_num * 3 + len(favorite_artist)

@audit_log
def validate_access(level, threshold):
    """Compares access level against the threshold."""
    if level >= threshold:
        return "ACCESS GRANTED"
    else:
        return "ACCESS DENIED"
    
# Exercise 2-------------------------------------------------------------------------------------------------------------------------------
import functools

def audit_log(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        # Note: In recursion, this will print at every level 
        # unless logic is added to only print on the first call.
        print("Authorization Started")
        result = func(*args, **kwargs)
        print("Authorization Completed")
        return result
    return wrapper

@audit_log
def signal_shutdown(power):
    # Base case
    if power == 0:
        return 0
    
    # Recursive behavior
    print(f"Current signal strength: {power}")
    return 1 + signal_shutdown(power - 1)

# Initialize
CONTROL_NUM = 5
FAVORITE_ARTIST = "DANIEL RADCLIFF"
initial_power = CONTROL_NUM + len(FAVORITE_ARTIST)

# Execute
total_calls = signal_shutdown(initial_power)
print(f"Total Recursive Calls: {total_calls}")