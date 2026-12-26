
import re


def clean_text(text: str) -> str:
    """
    Clean extracted PDF text while preserving
    policy clauses, headings and paragraph structure.
    """

    if not text:
        return ""

    # Normalize Windows and Mac line endings
    text = text.replace("\r\n", "\n")
    text = text.replace("\r", "\n")

    # Remove repeated spaces and tabs within lines
    text = re.sub(r"[ \t]+", " ", text)

    # Remove spaces at the beginning and end of lines
    lines = [line.strip() for line in text.split("\n")]

    # Keep at most one blank line between paragraphs
    cleaned_lines = []
    previous_blank = False

    for line in lines:

        if not line:
            if not previous_blank:
                cleaned_lines.append("")

            previous_blank = True

        else:
            cleaned_lines.append(line)
            previous_blank = False

    text = "\n".join(cleaned_lines)

    return text.strip()


def preprocess_documents(pages: list) -> list:
    """
    Preprocess extracted page records.

    Retains document identifiers, page numbers
    and metadata from the extraction stage.
    """

    processed_pages = []

    for page in pages:

        processed_page = page.copy()

        processed_page["text"] = clean_text(
            page.get("text", "")
        )

        processed_page["character_count"] = len(
            processed_page["text"]
        )

        processed_pages.append(processed_page)

    return processed_pages
