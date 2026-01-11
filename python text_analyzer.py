import string
from collections import Counter
STOPWORDS = {
    "is", "a", "the", "and", "or", "of", "to", "in", "on", "for",
    "with", "that", "this", "it", "as", "an", "are", "was"
}
def clean_text(text):
    text = text.lower()
    # Remove punctuation
    text = text.translate(str.maketrans('', '', string.punctuation))
    return text
def analyze_text(text):
    cleaned_text = clean_text(text)
    words = cleaned_text.split()
    filtered_words = [word for word in words if word not in STOPWORDS]
    total_words = len(filtered_words)
    word_freq = Counter(filtered_words)
    top_5_words = word_freq.most_common(5)
    sentences = [s for s in text.split('.') if s.strip()]
    sentence_lengths = [len(sentence.split()) for sentence in sentences]
    avg_sentence_length = sum(sentence_lengths) / len(sentence_lengths) if sentences else 0
    return {
        "total_words": total_words,
        "top_5_words": top_5_words,
        "total_sentences": len(sentences),
        "average_sentence_length": round(avg_sentence_length, 2)
    }
def export_results(results, filename="text_analysis_report.txt"):
    with open(filename, "w") as file:
        file.write("TEXT ANALYSIS REPORT\n")
        file.write("-------------------\n")
        file.write(f"Total Words: {results['total_words']}\n\n")

        file.write("Top 5 Frequent Words:\n")
        for word, count in results["top_5_words"]:
            file.write(f"{word} : {count}\n")

        file.write("\nSentence Statistics:\n")
        file.write(f"Total Sentences: {results['total_sentences']}\n")
        file.write(f"Average Sentence Length: {results['average_sentence_length']} words\n")

if __name__ == "__main__":
    input_text = input("Enter a paragraph:\n")
    results = analyze_text(input_text)
    print("\nTEXT ANALYSIS REPORT")
    print("-------------------")
    print("Total Words:", results["total_words"])
    print("\nTop 5 Frequent Words:")
    for word, count in results["top_5_words"]:
        print(f"{word} : {count}")
    print("\nSentence Statistics:")
    print("Total Sentences:", results["total_sentences"])
    print("Average Sentence Length:", results["average_sentence_length"], "words")
    export_results(results)
    print("\nReport exported to 'text_analysis_report.txt'")

