def lookup_cve(cve):
    cves = {
        "CVE-2021-44228": "Log4Shell - RCE vulnerability",
        "CVE-2023-23397": "Outlook privilege escalation"
    }
    return cves.get(cve, "CVE Not Found")
