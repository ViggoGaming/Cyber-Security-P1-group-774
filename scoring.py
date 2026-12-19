import re
from datetime import date

RELIABILITY = {
    "Talos CTI": 1.0,
    "DFIR Report": 1.0,
    "Google Threat Intelligence Group": 1.0,
}

IOC = {"URL", "DOMAIN", "IPV4", "IPV6", "MD5", "SHA1", "SHA256", "EMAIL", "FILEPATH", "REGISTRY-KEYS"}
REF_RE = re.compile(r"\breferences?\b|\bsources?\b|\bfurther reading\b", re.I)
GITHUB_RE = re.compile(r"https?://(?:www\.)?github\.com/\S+", re.I)


def score_article(source, text, entities, html=None, pub_date=None):
    found = {e["label"] for e in entities}
    words = len((text or "").split())
    content = f"{text or ''}\n{html or ''}"

    complete = {
        "publication_date": int(bool(pub_date)),
        "threat_actor": int("THREAT-ACTOR" in found),
        "sector_country": int("SECTOR" in found or "LOC" in found),
        "malware_family": int("MALWARE" in found),
        "tool": int("TOOL" in found),
        "mitre_attack": int("MITRE-TACTIC" in found),
        "references": int(bool(REF_RE.search(text or ""))),
        "depth_ge_400": int(words >= 400),
    }

    if pub_date:
        days = max(0, (date.today() - pub_date).days)
        timely = {"days_old": days, "score": round(max(0.0, 1.0 - days / 365), 3)}
    else:
        timely = None

    if GITHUB_RE.search(content) and any(label in found for label in IOC):
        interop = 0.7
    else:
        interop = 0.4

    actionable = {
        "ioc": int(any(label in found for label in IOC)),
        "mitre_ttp": int("MITRE-TACTIC" in found),
        "cve": int("CVE" in found),
        "threat_actor": int("THREAT-ACTOR" in found),
        "service": int("SERVICE" in found),
    }

    return {
        "entities": sorted(found),
        "completeness": complete,
        "completeness_score": sum(complete.values()) / len(complete),
        "timeliness": timely,
        "reliability": RELIABILITY.get(source, 0.2),
        "interoperability": interop,
        "actionability": actionable,
        "actionability_score": sum(actionable.values()) / len(actionable),
    }
