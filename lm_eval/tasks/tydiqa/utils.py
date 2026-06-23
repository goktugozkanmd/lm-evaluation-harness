"""Utilities for TyDiQA-GoldP."""

import re
import string
from collections import Counter


LANGUAGE_PREFIXES = {
    "ar": "arabic",
    "bn": "bengali",
    "en": "english",
    "fi": "finnish",
    "id": "indonesian",
    "ko": "korean",
    "ru": "russian",
    "sw": "swahili",
    "te": "telugu",
}


def normalize_answer(text):
    """Apply the normalization used by the SQuAD 1.1 evaluation script."""

    def lower(text):
        return text.lower()

    def remove_punc(text):
        exclude = set(string.punctuation)
        return "".join(char for char in text if char not in exclude)

    def remove_articles(text):
        return re.sub(r"\b(a|an|the)\b", " ", text)

    def white_space_fix(text):
        return " ".join(text.split())

    return white_space_fix(remove_articles(remove_punc(lower(text))))


def f1_score(prediction, ground_truth):
    prediction_tokens = normalize_answer(prediction).split()
    ground_truth_tokens = normalize_answer(ground_truth).split()
    common = Counter(prediction_tokens) & Counter(ground_truth_tokens)
    num_same = sum(common.values())
    if num_same == 0:
        return 0
    precision = num_same / len(prediction_tokens)
    recall = num_same / len(ground_truth_tokens)
    return (2 * precision * recall) / (precision + recall)


def exact_match_score(prediction, ground_truth):
    return int(normalize_answer(prediction) == normalize_answer(ground_truth))


def metric_max_over_ground_truths(metric_fn, prediction, ground_truths):
    return max(metric_fn(prediction, ground_truth) for ground_truth in ground_truths)


def process_docs_lang(dataset, lang):
    prefix = f"{LANGUAGE_PREFIXES[lang]}-"
    return dataset.filter(lambda doc: doc["id"].startswith(prefix))


def process_results_goldp(doc, results):
    ground_truths = doc["answers"]["text"]
    prediction = results[0].strip()
    exact_match = metric_max_over_ground_truths(
        exact_match_score, prediction, ground_truths
    )
    f1 = metric_max_over_ground_truths(f1_score, prediction, ground_truths)
    return {"exact_match": exact_match, "f1": f1}


def process_docs_ar(dataset):
    return process_docs_lang(dataset, "ar")


def process_docs_bn(dataset):
    return process_docs_lang(dataset, "bn")


def process_docs_en(dataset):
    return process_docs_lang(dataset, "en")


def process_docs_fi(dataset):
    return process_docs_lang(dataset, "fi")


def process_docs_id(dataset):
    return process_docs_lang(dataset, "id")


def process_docs_ko(dataset):
    return process_docs_lang(dataset, "ko")


def process_docs_ru(dataset):
    return process_docs_lang(dataset, "ru")


def process_docs_sw(dataset):
    return process_docs_lang(dataset, "sw")


def process_docs_te(dataset):
    return process_docs_lang(dataset, "te")
