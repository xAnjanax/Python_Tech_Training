# Convert a recording duration 

duration = int(input("Enter the duration in seconds: "))
minutes = 0

if duration > 60:
    minutes = int(duration / 60) 

remaining_seconds = duration % 60 

print(minutes, ":", remaining_seconds)