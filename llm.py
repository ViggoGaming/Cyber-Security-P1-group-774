import json

import requests

from config import LLM_API_KEY, LLM_MODEL, LLM_URL

job_roles = [
    "CISO",
    "Communication Team",
    "CTI Analyst",
    "DFIR",
    "Soc Analyst",
    "Penetration Tester",
]

roles_list_string = "\n".join(f"- {role}" for role in job_roles)

SYSTEM_PROMPT = f"""You classify cyber threat intelligence (CTI) articles by which job roles they are relevant to.

Allowed roles (use these exact strings only):
{roles_list_string}

Return ONLY valid JSON with this shape:
{{"roles": ["Role Name", ...]}}

Rules:
* Include a role only if the article is meaningfully useful for that roles day to day work.
* Use precision over breadth removing roles with weak relevance.
* Do not invent roles outside the allowed list.
* Do not include markdown, extra text or extra keys.
"""


def classify_roles_llm(article_text: str) -> list[str]:
    if not LLM_API_KEY:
        raise RuntimeError("No api key found")

    if not (article_text or "").strip():
        return []

    response = requests.post(
        url=LLM_URL,
        headers={
            "Authorization": f"Bearer {LLM_API_KEY}",
            "Content-Type": "application/json",
        },
        data=json.dumps(
            {
                "model": LLM_MODEL,
                "messages": [
                    {"role": "system", "content": SYSTEM_PROMPT},
                    {"role": "user", "content": article_text},
                ],
                "response_format": {"type": "json_object"},
            }
        ),
        timeout=60,
    )
    response.raise_for_status()

    content = response.json()["choices"][0]["message"]["content"]
    payload = json.loads(content)
    return payload.get("roles", [])