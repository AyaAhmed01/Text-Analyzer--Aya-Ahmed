import re
import sys
from collections import Counter

def analyze_text(file_path):
    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            content = file.read()

        # Sentence Count
        # Splits by '.', '!', '?', 'newline' (even if repeated but not for the dot (.)) followed by whitespace/newline
        sentences = re.split(r'(?<!\.)[.!?](?=[ \n])|\n+', content)
        sentences = [s for s in sentences if s.strip()]
        sentence_count = len(sentences)


        # Word List 
        clean_text = re.sub(r'\\', '', content)
        words = re.findall(r"\b[\w-]+(?:'[\w-]+)?\b", clean_text.lower())
        
        word_count = len(words)

        # Top 10 Most Frequent Words
        word_freq = Counter(words)
        top_10 = word_freq.most_common(10)

        return {
            "word_count": word_count,
            "sentence_count": sentence_count,
            "top_10": top_10
        }

    except FileNotFoundError:
        return "Error: file not found."

def main(target_file):
    results = analyze_text(target_file)

    if isinstance(results, str):
        print(results)
    else:
        print("--- Text Analysis Results ---")
        print(f"Total Word Count: {results['word_count']}")
        print(f"Total Sentence Count: {results['sentence_count']}")
        print("\nTop 10 Most Frequent Words:")
        for word, count in results['top_10']:
            print(f"- {word}: {count}")

if __name__ == "__main__":

    if len(sys.argv) < 2:
        print("Usage: python script.py <path_to_text_file>")
    else:
        target_file = sys.argv[1]
        main(target_file)