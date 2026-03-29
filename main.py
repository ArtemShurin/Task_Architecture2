import requests
import re
from collections import Counter

def load_words(filepath):
    with open(filepath, 'r') as f:
        return set(line.strip().lower() for line in f if line.strip())

def stream_word_count(url, target_words):
    response = requests.get(url, stream=True)
    response.raise_for_status()

    counter = Counter()

    remainder = ""

    for chunk in response.iter_content(chunk_size=4096, decode_unicode=True):
        if not chunk:
            continue

        chunk = remainder + chunk.lower()

        words = re.findall(r'\b\w+\b', chunk)

        if chunk[-1].isalnum():
            remainder = words.pop() if words else chunk
        else:
            remainder = ""

        counter.update(words)

    if remainder:
        counter.update([remainder])

  
    return {word: counter[word] for word in target_words}

def main():
    words_file = "words.txt"
    url = "https://eng.mipt.ru/why-mipt/"

    target_words = load_words(words_file)
    frequencies = stream_word_count(url, target_words)

    print(frequencies)

if __name__ == "__main__":
    main()