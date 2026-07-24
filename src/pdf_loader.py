# Import Path to work with folders/files easily.
# Import PdfReader to read PDF documents.
# Create load_pdfs() function to load all PDFs from a folder.
# Initialize an empty documents list to store extracted data.
# Convert the folder path (pdfs/) into a Path object.
# Find all PDF files using glob("*.pdf").
# Print the number of PDFs found.
# Loop through each PDF file one by one.
# Use try-except to prevent the program from crashing on bad PDFs.
# Open the current PDF using PdfReader.
# Loop through every page in the PDF.
# Extract text from the current page using extract_text().
# Create a dictionary containing filename, page, and text.
# Append the dictionary to the documents list.
# If an error occurs, print the filename and error message.
# Return the complete documents list after all PDFs are processed.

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

                documents.append(
                    {
                        "filename": pdf_file.name,
                        "page": page_num + 1,
                        "text": text if text else ""
                    }
                )

        except Exception as e:

            print(
                f"Error reading {pdf_file.name}: {e}"
            )

    return documents


# if __name__ == "__main__":

#     docs = load_pdfs()

#     print(f"\nLoaded {len(docs)} pages\n")

#     for doc in docs[:3]:

#         print("=" * 60)

#         print(doc["filename"])

#         print(f"Page: {doc['page']}")

#         print(doc["text"][:200])

#         print()