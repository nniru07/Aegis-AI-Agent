def analyze_siem_log(log):
    if "failed login" in log.lower():
        return "Possible Brute Force Attack"
    elif "malware" in log.lower():
        return "Malware Detected"
    elif "unauthorized" in log.lower():
        return "Unauthorized Access"
    else:
        return "Normal Activity"
