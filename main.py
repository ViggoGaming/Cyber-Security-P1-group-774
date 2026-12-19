import json
import xml.etree.ElementTree as ET
from email.utils import parsedate_to_datetime
from pathlib import Path

import trafilatura

from config import SOURCES
from content import extract_content_criteria
from llm import classify_roles_llm
from mapping import map_roles
from ner import extract_entities, load_model
from scoring import score_article

out_path = "./data/articles.json"


def main():
    print("Loading NER model")
    load_model()

    Path(out_path).parent.mkdir(exist_ok=True)
    articles = json.loads(Path(out_path).read_text()) if Path(out_path).exists() else []
    print(f"Saving to {out_path}")

    for name, feed in SOURCES.items():
        print("=" * 50)
        print(name)

        root = ET.fromstring(trafilatura.fetch_url(feed))

        for item in root.find("channel").findall("item"):
            link = item.findtext("link")
            title = item.findtext("title")
            pub_date = parsedate_to_datetime(item.findtext("pubDate")).date()

            print("-" * 50)
            print("link:", link)
            print("title:", title)
            print("date:", pub_date)

            html = trafilatura.fetch_url(link)
            doc = trafilatura.bare_extraction(html, url=link, with_metadata=True)
            entities = extract_entities(doc.text)

            scores = score_article(
                name,
                doc.text,
                entities,
                html=html,
                pub_date=pub_date,
            )
            content = extract_content_criteria(doc.text, entities)
            role_scores, roles_manual = map_roles(scores, content, link=link)

            try:
                roles_llm = classify_roles_llm(f"Title: {title}\n\n{doc.text}")
            except Exception as e:
                print(f"LLM classification failed: {e}")
                roles_llm = []

            record = {
                "source": name,
                "link": link,
                "title": title,
                "pub_date": str(pub_date),
                "scores": scores,
                "content": content,
                "role_scores": role_scores,
                "roles_manual": roles_manual,
                "roles_llm": roles_llm,
            }
            articles = [a for a in articles if a.get("link") != link]
            articles.append(record)
            Path(out_path).write_text(json.dumps(articles, indent=2))
            print(f"saved ({len(articles)} total)")

            print("entities:", ", ".join(scores["entities"] or []))
            print("content:", ", ".join(k for k, v in content.items() if v) or "none")
            print("roles_manual:", ", ".join(roles_manual) or "none")
            print("roles_llm:", ", ".join(roles_llm) or "none")
            print("role_scores:", role_scores)
            print("completeness:")
            for label, value in scores["completeness"].items():
                print(f"  {label}: {value}")
            print(f"  score: {scores['completeness_score']}")

            t = scores["timeliness"]
            if t is None:
                print("timeliness: n/a")
            else:
                print(f"timeliness: {t['days_old']} days -> {t['score']}")
            print("reliability:", scores["reliability"])
            print("interoperability:", scores["interoperability"])

            print("actionability:")
            for label, value in scores["actionability"].items():
                print(f"  {label}: {value}")
            print(f"  score: {scores['actionability_score']}")


if __name__ == "__main__":
    main()
