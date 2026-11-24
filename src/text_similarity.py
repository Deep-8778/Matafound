import spacy
from collections.abc import Iterable

nlp = spacy.load("en_core_web_md")


def as_text(value) -> str:
    if isinstance(value, str):
        return value

    if isinstance(value, Iterable):
        return " ".join(str(item) for item in value if item is not None)

    return str(value)


def similarity(text_a, text_b) -> float:
    text_a = as_text(text_a)
    text_b = as_text(text_b)

    doc_a = nlp(text_a)
    doc_b = nlp(text_b)
    return doc_a.similarity(doc_b)