from pathlib import Path
from pypdf import PdfReader


def load_pdfs(pdf_folder="pdfs"):
    """
    Load all PDFs from a folder.

    Returns:
        List[dict]
    """

    documents = []

    pdf_path = Path(pdf_folder)
    pdf_files = list(pdf_path.glob("*.pdf"))

    print(f"Found {len(pdf_files)} PDFs")

    for pdf_file in pdf_files:

        try:

            reader = PdfReader(str(pdf_file))

            for page_num, page in enumerate(reader.pages):

                text = page.extract_text()

                if not text or not text.strip():
                    continue

                documents.append(
                    {
                        "filename": pdf_file.name,
                        "page": page_num + 1,
                        "text": text.strip(),
                    }
                )

        except Exception as e:

            print(
                f"Error reading {pdf_file.name}: {e}"
            )

    return documents


def load_uploaded_pdfs(uploaded_files):
    """
    Load PDFs uploaded through Streamlit.

    Args:
        uploaded_files: List of uploaded files from st.file_uploader()

    Returns:
        List[dict]
    """

    documents = []

    for uploaded_file in uploaded_files:

        try:

            reader = PdfReader(uploaded_file)

            for page_num, page in enumerate(reader.pages):

                text = page.extract_text()

                if not text or not text.strip():
                    continue

                documents.append(
                    {
                        "filename": uploaded_file.name,
                        "page": page_num + 1,
                        "text": text.strip(),
                    }
                )

        except Exception as e:

            print(
                f"Error reading {uploaded_file.name}: {e}"
            )

    return documents


# Example Usage
if __name__ == "__main__":

    docs = load_pdfs()

    print(f"\nLoaded {len(docs)} pages\n")

    for doc in docs[:3]:

        print("=" * 60)
        print(doc["filename"])
        print(f"Page: {doc['page']}")
        print(doc["text"][:200])
        print()