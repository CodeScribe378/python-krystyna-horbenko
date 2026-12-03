import re

BAD_WORDS_UA = [
    "хуй", "хуя", "хую", "хуєм", "хує", "хуї",
    "пизда", "пизди", "пизду", "пиздою", "пиздити",
    "єбати", "єбать", "єбало", "єбаний", "єбучий",
    "курва", "курви", "курвисько",
    "блядь", "бля", "блядина",
    "сука", "суки", "сучка", "сучий",
    "мразь", "гандон", "гондон",
    "довбойоб", "долбойоб", "дебіл", "ідіот",
    "падло", "паскуда", "скотина",
]
def contains_profanity(description: str) -> bool:
    text = description.lower()
    for word in BAD_WORDS_UA:
        if re.search(rf"\b{re.escape(word)}\b", text):
            return True
    return False

