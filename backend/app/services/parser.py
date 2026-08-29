from io import BytesIO

from pypdf import PdfReader


ALLOWED_EXTENSIONS = {".pdf", ".txt"}


def extract_text(filename: str, content: bytes) -> str:
    extension = "." + filename.rsplit(".", 1)[-1].lower() if "." in filename else ""

    if extension not in ALLOWED_EXTENSIONS:
        raise ValueError("Only PDF and TXT resume files are supported.")

    if extension == ".txt":
        return content.decode("utf-8", errors="ignore").strip()

    reader = PdfReader(BytesIO(content))
    pages = [page.extract_text() or "" for page in reader.pages]
    return "\n".join(pages).strip()
