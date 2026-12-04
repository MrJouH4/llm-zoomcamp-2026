import time
from ingest import load_faq_data
from sqlitesearch import TextSearchIndex

documents = load_faq_data()

index = TextSearchIndex(
    text_fields=["question", "answer", "section"],
    keyword_fields=["course"],
    db_path="faq.db"
)


if __name__ == "__main__":
    print(f"Loaded {len(documents)} documents")