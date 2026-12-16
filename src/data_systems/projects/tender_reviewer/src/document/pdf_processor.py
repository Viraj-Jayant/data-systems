"""PDF slicing utilities independent of Google ADK."""
from __future__ import annotations

from io import BytesIO
from pathlib import Path
from pypdf import PdfReader, PdfWriter


def slice_pdf(path: str | Path, page_indexes: list[int]) -> bytes:
    """Return selected zero-based PDF pages as PDF bytes."""
    reader = PdfReader(str(path))
    writer = PdfWriter()
    page_count = len(reader.pages)

    invalid = [i for i in page_indexes if i < 0 or i >= page_count]
    if invalid:
        raise IndexError(
            f"Page indexes {invalid} are outside document range 0..{page_count - 1}."
        )

    for index in page_indexes:
        writer.add_page(reader.pages[index])

    buffer = BytesIO()
    writer.write(buffer)
    return buffer.getvalue()


def extract_pages_text(path: str | Path, page_indexes: list[int]) -> str:
    """Return selected zero-based pages as labelled plain text."""
    reader = PdfReader(str(path))
    page_count = len(reader.pages)

    invalid = [i for i in page_indexes if i < 0 or i >= page_count]
    if invalid:
        raise IndexError(
            f"Page indexes {invalid} are outside document range 0..{page_count - 1}."
        )

    return "\n\n".join(
        f"--- Page {index + 1} ---\n{reader.pages[index].extract_text() or ''}"
        for index in page_indexes
    )
