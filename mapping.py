from config import ROLE_THRESHOLDS

VERY_HIGH = 1.2
HIGH = 0.8
MEDIUM = 0.4
LOW = 0.15
VERY_LOW = -0.5

ROLES = ["CISO", "Communication Team", "CTI Analyst", "DFIR", "Soc Analyst", "Penetration Tester"]

WEIGHTS = {
    "completeness":     {"CISO": VERY_LOW,  "Communication Team": VERY_LOW,  "CTI Analyst": VERY_LOW,  "DFIR": HIGH,      "Soc Analyst": MEDIUM,    "Penetration Tester": HIGH},
    "timeliness":       {"CISO": VERY_LOW,  "Communication Team": HIGH,      "CTI Analyst": MEDIUM,    "DFIR": LOW,       "Soc Analyst": MEDIUM,    "Penetration Tester": VERY_LOW},
    "reliability":      {"CISO": HIGH,      "Communication Team": VERY_LOW,  "CTI Analyst": MEDIUM,    "DFIR": MEDIUM,    "Soc Analyst": MEDIUM,    "Penetration Tester": LOW},
    "actionability":    {"CISO": VERY_HIGH, "Communication Team": MEDIUM,    "CTI Analyst": MEDIUM,    "DFIR": LOW,       "Soc Analyst": HIGH,      "Penetration Tester": HIGH},
    "interoperability": {"CISO": VERY_LOW,  "Communication Team": VERY_LOW,  "CTI Analyst": HIGH,      "DFIR": HIGH,      "Soc Analyst": VERY_HIGH, "Penetration Tester": LOW},
    "ioc":              {"CISO": VERY_LOW,  "Communication Team": VERY_LOW,  "CTI Analyst": VERY_LOW,  "DFIR": LOW,       "Soc Analyst": MEDIUM,    "Penetration Tester": MEDIUM},
    "cve":              {"CISO": LOW,       "Communication Team": VERY_LOW,  "CTI Analyst": HIGH,      "DFIR": LOW,       "Soc Analyst": LOW,       "Penetration Tester": MEDIUM},
    "ttp":              {"CISO": LOW,       "Communication Team": HIGH,      "CTI Analyst": LOW,       "DFIR": VERY_LOW,  "Soc Analyst": LOW,       "Penetration Tester": LOW},
    "attack_chain":     {"CISO": HIGH,      "Communication Team": VERY_LOW,  "CTI Analyst": VERY_HIGH, "DFIR": MEDIUM,    "Soc Analyst": HIGH,      "Penetration Tester": LOW},
    "malware":          {"CISO": VERY_LOW,  "Communication Team": VERY_LOW,  "CTI Analyst": HIGH,      "DFIR": MEDIUM,    "Soc Analyst": VERY_LOW,  "Penetration Tester": HIGH},
    "threat_actor":     {"CISO": VERY_LOW,  "Communication Team": LOW,       "CTI Analyst": VERY_HIGH, "DFIR": VERY_HIGH, "Soc Analyst": VERY_HIGH, "Penetration Tester": VERY_LOW},
    "victimology":      {"CISO": VERY_LOW,  "Communication Team": LOW,       "CTI Analyst": MEDIUM,    "DFIR": LOW,       "Soc Analyst": VERY_HIGH, "Penetration Tester": VERY_HIGH},
    "detection_rules":  {"CISO": LOW,       "Communication Team": VERY_LOW,  "CTI Analyst": MEDIUM,    "DFIR": HIGH,      "Soc Analyst": MEDIUM,    "Penetration Tester": VERY_LOW},
    "mitigations":      {"CISO": HIGH,      "Communication Team": VERY_LOW,  "CTI Analyst": LOW,       "DFIR": VERY_HIGH, "Soc Analyst": VERY_LOW,  "Penetration Tester": LOW},
    "executive":        {"CISO": VERY_HIGH, "Communication Team": MEDIUM,    "CTI Analyst": LOW,       "DFIR": VERY_LOW,  "Soc Analyst": VERY_LOW,  "Penetration Tester": VERY_LOW},
    "offensive":        {"CISO": MEDIUM,    "Communication Team": VERY_LOW,  "CTI Analyst": HIGH,      "DFIR": LOW,       "Soc Analyst": MEDIUM,    "Penetration Tester": VERY_HIGH},
    "depth":            {"CISO": LOW,       "Communication Team": VERY_HIGH, "CTI Analyst": VERY_LOW,  "DFIR": LOW,       "Soc Analyst": VERY_LOW,  "Penetration Tester": MEDIUM},
}


def article_values(scores, content):
    return {
        "completeness": scores.get("completeness_score") or 0,
        "timeliness": (scores.get("timeliness") or {}).get("score") or 0,
        "reliability": scores.get("reliability") or 0,
        "actionability": scores.get("actionability_score") or 0,
        "interoperability": scores.get("interoperability") or 0,
        "ioc": content.get("ioc") or 0,
        "cve": content.get("cve") or 0,
        "ttp": content.get("ttp") or 0,
        "attack_chain": content.get("attack_chain") or 0,
        "malware": content.get("malware") or 0,
        "threat_actor": content.get("threat_actor") or 0,
        "victimology": content.get("victimology") or 0,
        "detection_rules": content.get("detection_rules") or 0,
        "mitigations": content.get("mitigations") or 0,
        "executive": content.get("executive") or 0,
        "offensive": content.get("offensive") or 0,
        "depth": content.get("depth") or 0,
    }


def score_role(role, values):
    weighted_sum = 0.0
    weight_abs = 0.0
    for criteria_name, value in values.items():
        weight = WEIGHTS[criteria_name][role]
        weighted_sum += weight * float(value)
        weight_abs += abs(weight)
    if weight_abs == 0:
        return 0.0
    return round(weighted_sum / weight_abs, 3)


def map_roles(scores, content, link=None):
    values = article_values(scores, content)
    role_scores = {}
    matched_roles = []
    for role in ROLES:
        score = score_role(role, values)
        role_scores[role] = score
        if score >= ROLE_THRESHOLDS[role]:
            matched_roles.append(role)
    return role_scores, matched_roles
