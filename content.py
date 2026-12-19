import re

IOC = {"URL", "DOMAIN", "IPV4", "IPV6", "MD5", "SHA1", "SHA256", "EMAIL", "FILEPATH", "REGISTRY-KEYS"}

ATTACK_CHAIN_RE = re.compile(r"kill chain|attack chain|attack timeline", re.I)
DETECTION_RE = re.compile(r"YARA|Sigma|SIEM|detection rules?|hunting query", re.I)
MITIGATION_RE = re.compile(r"mitigat\w*|recommend\w*|remediat\w*", re.I)
CVE_RE = re.compile(r"CVE-\d{4}-\d+", re.I)
VICTIM_RE = re.compile(r"\bvictims?\b|\btargets?\b|\btargeted\b",re.I)

EXECUTIVE_RE = re.compile(
    r"\b(CISO|board|executive|risk management|governance|business impact|"
    r"strategic|leadership)\b",
    re.I,
)

COMMS_RE = re.compile(
    r"\b(?:awareness|stakeholder|"
    r"customer notification|press release|"
    r"external communication)\b",
    re.I,
)

OFFENSIVE_RE = re.compile(
    r"\b(?:"
    r"privilege escalation|lateral movement|authentication bypass|"
    r"proof-of-concept|PoC|shellcode|"
    r"remote code execution|RCE|post-exploitation|"
    r"exploit(?:ation)?|"
    r"zero-day|0-day|tradecraft"
    r")\b",
    re.I,
)

OFFENSIVE_MIN_HITS = 6


def extract_content_criteria(text: str, entities: list) -> dict:
    found = []
    for e in entities:
        found.append(e["label"])

    body = text or ""
    words = len(body.split())
    offensive_hits = len(list(OFFENSIVE_RE.finditer(body)))

    return {
        "ioc": int(any(label in found for label in IOC)),
        "cve": int("CVE" in found or bool(CVE_RE.search(body))),
        "ttp": int("MITRE-TACTIC" in found),
        "attack_chain": int(bool(ATTACK_CHAIN_RE.search(body))),
        "malware": int("MALWARE" in found),
        "threat_actor": int("THREAT-ACTOR" in found),
        "victimology": int(
                any(label in found for label in ("SECTOR", "LOC", "ORG"))
                and bool(VICTIM_RE.search(body))),
        "detection_rules": int(bool(DETECTION_RE.search(body))),
        "mitigations": int(bool(MITIGATION_RE.search(body))),
        "executive": int(bool(EXECUTIVE_RE.search(body))),
        "comms": int(bool(COMMS_RE.search(body))),
        "offensive": int(offensive_hits >= OFFENSIVE_MIN_HITS),
        "depth": int(words >= 400),
    }
