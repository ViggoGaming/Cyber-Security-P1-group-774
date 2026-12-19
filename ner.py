from transformers import pipeline

ner_model = None


def load_model():
    global ner_model
    if ner_model is None:
        ner_model = pipeline("token-classification", model="attack-vector/SecureModernBERT-NER", aggregation_strategy="first")
    return ner_model


def extract_entities(text):
    if not text:
        return []

    model = load_model()
    entities = []
    for i in range(0, len(text), 450):
        for p in model(text[i : i + 450]):
            word = p["word"].strip()
            if word:
                entities.append({
                    "label": p["entity_group"],
                    "word": word,
                    "score": float(p["score"]),
                })
    return entities
