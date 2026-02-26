import fitz  # PyMuPDF
from crewai.tools import tool
from crewai_tools import SerperDevTool

# --------------------------------
# Optional Search Tool
# --------------------------------
search_tool = SerperDevTool()

# --------------------------------
# Financial PDF Reader Tool
# --------------------------------

@tool("Financial Document Reader")
def read_financial_document(path: str = "data/sample.pdf") -> str:
    """
    Reads and extracts text from a financial PDF document.

    Args:
        path: Path to the PDF file.

    Returns:
        Extracted and cleaned text (limited to avoid token explosion).
    """

    full_report = ""

    try:
        doc = fitz.open(path)
        for page in doc:
            full_report += page.get_text() + "\n"
        doc.close()

    except Exception as e:
        return f"Error reading document: {str(e)}"

    # Clean extra whitespace
    while "\n\n" in full_report:
        full_report = full_report.replace("\n\n", "\n")

    # Limit to ~1500 words (safe for Groq TPM)
    words = full_report.split()
    if len(words) > 800:
        full_report = " ".join(words[:1500]) + "\n\n[Document truncated to fit token limits.]"

    return full_report