from pathlib import Path
import json
from utils import parsed_log_line



def analyze_logs():
    log_file = Path("logs/app.log")
    print(log_file)
    summary = {
        "INFO": 0,
        "ERROR": 0,
        "WARNING": 0,
        "TOTAL_LINES": 0
    }

    if not log_file.exists():
        print("Log file not found")
        return
    
    

    parsed_logs = []
    f= open(log_file,'r')
    for line in f:
        summary["TOTAL_LINES"]+=1
        parsed = parsed_log_line(line)
        #print(f" Parsed data : {parsed}")
        if parsed:
            parsed_logs.append(parsed)
            level = parsed["level"]
            summary[level]+=1
            print(summary)



    f=open("reports.json",'w')
    json.dump(summary, f, indent=4)


if __name__=='__main__':
    analyze_logs()