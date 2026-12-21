import re


def split_sections(markdown: str) -> list[tuple[str, str]]:
    """Split markdown into sections using headings."""

    sections = []
    current_section = "General"
    current_lines = []

    for line in markdown.splitlines():

        heading = re.match(r"^#{1,6}\s+(.+)$", line)

        if heading:
            if current_lines:
                text = "\n".join(current_lines).strip()

                if text:
                    sections.append((current_section, text))

            current_section = heading.group(1).strip()
            current_lines = []

        else:
            current_lines.append(line)

    if current_lines:
        text = "\n".join(current_lines).strip()

        if text:
            sections.append((current_section, text))

    return sections


def split_words(
    text: str,
    max_words: int = 120,
    overlap: int = 20
) -> list[str]:

    """Split long text into overlapping word chunks."""

    if max_words <= 0 or overlap < 0 or overlap >= max_words:
        raise ValueError("Invalid chunk size or overlap")

    words = text.split()

    pieces = []
    start = 0

    while start < len(words):

        pieces.append(" ".join(words[start:start + max_words]))

        if start + max_words >= len(words):
            break

        start += max_words - overlap

    return pieces


def chunk_document(
    markdown: str,
    max_words: int = 120
) -> list[tuple[str, str]]:

    """Split document into section-based word chunks."""

    chunks = []

    for section, text in split_sections(markdown):

        pieces = split_words(text, max_words)

        for piece in pieces:
            chunks.append((section, piece))

    return chunks