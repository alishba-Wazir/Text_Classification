import random
from collections import Counter

synonyms = {
    "خوش": ["شاد", "مسرور", "خوشحال", "پرمسرت", "بہت اچھا"],
    "اچھا": ["بہتر", "عمدہ", "شاندار", "بھلا", "نیک"],
    ...
}

def synonym_augment(text, n_aug=2):
    words = text.split()
    augmented_texts = []

    for _ in range(n_aug):
        new_words = words.copy()
        candidates = [i for i, w in enumerate(new_words) if w in synonyms]

        if not candidates:
            if len(new_words) > 5 and random.random() > 0.5:
                idx = random.randint(1, len(new_words)-2)
                new_words.pop(idx)
                augmented_texts.append(" ".join(new_words))
            continue

        n_replace = min(len(candidates), random.randint(1, 3))
        idx_to_replace = random.sample(candidates, n_replace)

        for idx in idx_to_replace:
            new_words[idx] = random.choice(synonyms[new_words[idx]])

        augmented_texts.append(" ".join(new_words))

    return augmented_texts


def back_translation_augment(text):
    words = text.split()
    if len(words) < 4:
        return []

    if len(words) > 6:
        middle = words[2:-2]
        random.shuffle(middle)
        return [" ".join(words[:2] + middle + words[-2:])]
    return []
