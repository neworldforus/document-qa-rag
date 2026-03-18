from summarizer import summarize_text

text = """
OpenAI provides powerful AI models that can understand and generate human language.
These models are widely used for summarization, translation, and automation tasks.
"""

summary = summarize_text(text)

print("=== SUMMARY ===")
print(summary)