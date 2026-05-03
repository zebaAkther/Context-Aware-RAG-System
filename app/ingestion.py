import os
from app.loaders.pdf_loader import load_pdf
from app.loaders.docx_loader import load_docx
from app.loaders.csv_loader import load_csv
from langchain_text_splitters import RecursiveCharacterTextSplitter
from app.config import CHUNK_SIZE, CHUNK_OVERLAP


def load_documents(folder="documents"):
    docs = []

    if not os.path.exists(folder):
        print(f"❌ Folder '{folder}' not found")
        return docs

    for file in os.listdir(folder):
        path = os.path.join(folder, file)

        try:
            if file.endswith(".pdf"):
                text = load_pdf(path)

            elif file.endswith(".docx"):
                text = load_docx(path)

            elif file.endswith(".csv"):
                text = load_csv(path)

            elif file.endswith(".txt"):  # ✅ ADDED SUPPORT
                with open(path, "r", encoding="utf-8") as f:
                    text = f.read()

            else:
                print(f"⚠️ Skipping unsupported file: {file}")
                continue

            if text.strip():  # ✅ avoid empty docs
                docs.append(text)
            else:
                print(f"⚠️ Empty content in: {file}")

        except Exception as e:
            print(f"❌ Error loading {file}: {e}")

    return docs


def chunk_documents(docs):
    if not docs:
        print("❌ No documents to chunk")
        return []

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=CHUNK_SIZE,
        chunk_overlap=CHUNK_OVERLAP
    )

    chunks = []
    for doc in docs:
        chunks.extend(splitter.split_text(doc))

    return chunks