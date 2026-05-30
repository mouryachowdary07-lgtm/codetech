def summarize_text(article_text):
    # Using a pre-trained summarization pipeline (BART model)
    summarizer = pipeline("summarization", model="facebook/bart-large-cnn")
    
    # Generate the summary
    summary = summarizer(article_text, max_length=130, min_length=30, do_sample=False)
    
    return summary['summary_text']

if __name__ == "__main__":
    text = """[Insert your lengthy article text here]"""
    print("--- Original Text ---")
    print(text)
    print("\n--- Concise Summary ---")
    print(summarize_text(text))