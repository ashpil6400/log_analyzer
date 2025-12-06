def parsed_log_line(line):
    parts = line.strip().split(" ", 3)
    if len(parts) < 4:
        return None
    
    timestamp = parts[0] + " "+ parts[1]
    level = parts[2]
    message = parts[3]

    return {
        "timestamp" : timestamp,
        "level" : level,
        "message" : message

    }