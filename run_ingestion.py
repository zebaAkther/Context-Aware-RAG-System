from app.ingestion import load_documents, chunk_documents
from app.vectorstore import create_vectorstore, save_vectorstore


def main():
    print("🚀 Starting ingestion...")

    docs = load_documents("documents")
    print(f"✅ Loaded {len(docs)} documents")

    chunks = chunk_documents(docs)
    print(f"✅ Created {len(chunks)} chunks")

    vs = create_vectorstore(chunks)
    save_vectorstore(vs)

    print("✅ Vector DB created successfully!")


if __name__ == "__main__":
    main()