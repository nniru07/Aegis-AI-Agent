def soc_triage(alert):
    alert = alert.lower()
    if "malware" in alert or "brute force" in alert:
        return "HIGH", "Escalate to SOC L2"
    elif "unauthorized" in alert:
        return "MEDIUM", "Monitor closely"
    else:
        return "LOW", "Close alert"
