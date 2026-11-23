import spacy

nlp = spacy.load("en_core_web_md")


def similarity(text_a: str, text_b: str) -> float:
    doc_a = nlp(text_a)
    doc_b = nlp(text_b)
    return doc_a.similarity(doc_b)

score = similarity("light blue", "Black")
print(score)