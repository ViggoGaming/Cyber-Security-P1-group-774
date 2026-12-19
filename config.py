import os

SOURCES = {
    "Talos CTI": "https://blog.talosintelligence.com/rss/",
    "DFIR Report": "https://thedfirreport.com/feed/",
    "Google Threat Intelligence Group": "https://feeds.feedburner.com/threatintelligence/pvexyqv7v0v",
}

LLM_URL = "https://openrouter.ai/api/v1/chat/completions"
LLM_MODEL = "openrouter/free"
LLM_API_KEY = os.environ.get("OPENROUTER_API_KEY", "")

ROLE_THRESHOLDS = {
    "CISO": 0.059,
    "Communication Team": 0.132,
    "CTI Analyst": 0.164,
    "DFIR": 0.385,
    "Soc Analyst": 0.214,
    "Penetration Tester": 0.53,
}
