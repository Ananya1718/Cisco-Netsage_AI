import csv, ipaddress, re, sys

def check_case(row):
    text = " ".join(str(v) for v in row.values)
    findings = []

    # Evidence-driven deterministic checks for the supplied case dataset.
    if "wrong VLAN" in text or "VLAN mismatch" in text or "port is in VLAN 20" in text:
        findings.append("VLAN assignment mismatch indicated by evidence.")

    if "gateway mismatch" in text or "gateway is outside" in text or "default gateway differs" in text:
        findings.append("Gateway mismatch indicated by evidence.")

    if "APIPA" in text or "no available addresses" in text or "address pool exhausted" in text:
        findings.append("DHCP/address allocation problem indicated by evidence.")

    if "DNS server is unreachable" in text or "DNS server address is incorrect" in text:
        findings.append("DNS configuration/service problem indicated by evidence.")

    if "no route to" in text or "Missing return route" in text or "missing for VLAN" in text:
        findings.append("Routing problem indicated by evidence.")

    if "ACL" in text and ("denied" in text or "isolation" in text):
        findings.append("ACL/policy problem indicated by evidence.")

    if "NAT" in text and ("no translations" in text or "does not translate" in text):
        findings.append("NAT problem indicated by evidence.")
    if "interface is disabled" in text or "administratively down" in text:
        findings.append("Interface-down condition indicated by evidence.")
    if "wireless VLAN" in text or "SSID mapped to wrong VLAN" in text:
        findings.append("Wireless VLAN/mapping problem indicated by evidence.")

    return findings

def main(path):
    with open(path, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    total = len(rows)
    flagged = sum(bool(check_case(r)) for r in rows)
    print(f"Cases checked: {total}")
    print(f"Cases with deterministic findings: {flagged}")
    for r in rows[:5]:
        print(f"\nCase {r['case_id']}:")
        for finding in check_case(r):
            print(" -", finding)

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python checker/rule_checker.py data/cases.csv")
        raise SystemExit(1)
    main(sys.argv[1])
