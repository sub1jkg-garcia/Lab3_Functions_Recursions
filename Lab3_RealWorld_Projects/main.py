
from media_engine import play_count_stream, monitor                 # Exercise 3
from access_control import compute_access_level, validate_access    # Exercise 1

# Exercise 1
# User Inputs
CONTROL_NUM = 5
FAVORITE_ARTIST = "DANIEL RADCLIFF" # Ensure uppercase as per instructions

@monitor
def execute_streaming_analysis(limit):
    """
    Explicit Execution for Mission 3:
    Uses the generator to yield squared even numbers 
    without loading all data into memory.
    """
    # Converting the generator object into a list for processing
    return list(play_count_stream(limit))

def main():
    # 1. Compute Threshold
    threshold = CONTROL_NUM * 5
    
    # 2. Compute Access Level
    access_level = compute_access_level(CONTROL_NUM, FAVORITE_ARTIST)
    
    # 3. Execute Workflow and get Decision
    decision = validate_access(access_level, threshold)
    
    # Output Assessment Data
    print("-" * 30)
    print(f"Field                  | Student Entry")
    print("-" * 30)
    print(f"CONTROL_NUM Used       | {CONTROL_NUM}")
    print(f"FAVORITE_ARTIST Length | {len(FAVORITE_ARTIST)}")
    print(f"Computed Access Level  | {access_level}")
    print(f"Threshold Applied      | {threshold}")
    print(f"Final Authorization    | {decision}")
    print("-" * 30)

    # Exercise 3
    # 1. Define Limit (CONTROL_NUM + len(FAVORITE_ARTIST))
    stream_limit = CONTROL_NUM + len(FAVORITE_ARTIST) 
    
    # 2. Run the Decorated Generator
    generated_counts = execute_streaming_analysis(stream_limit)
    
    # 3. Aggregate Data (Total Plays and Record Count)
    total_plays = sum(generated_counts)
    num_records = len(generated_counts)

    # 4. Display Mission 3 Assessment Data
    print("\n" + "="*30)
    print("MISSION 3 ASSESSMENT DATA")
    print("-" * 30)
    print(f"Computed Stream Limit: {stream_limit}")
    print(f"Generated Play Counts: {generated_counts}")
    print(f"Total Plays          : {total_plays}")
    print(f"Number of Records    : {num_records}")
    print("="*30)

if __name__ == "__main__":
    main()