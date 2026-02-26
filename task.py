from crewai import Task
from agents import (
    financial_analyst,
    verifier,
    investment_advisor,
    risk_assessor
)
from tools import read_financial_document


# ----------------------------
# Verification (reads PDF)
# ----------------------------
verification = Task(
    description=(
        "Verify whether the uploaded file is a legitimate financial document.\n"
        "Use the Financial Document Reader tool to read the document at this exact file path: {file_path}\n"
        "Check for expected financial sections such as income statement, balance sheet, "
        "cash flow statement, or key financial ratios."
    ),
    expected_output="Clear validation report.",
    agent=verifier,
    tools=[read_financial_document],
    async_execution=False
)


# ----------------------------
# Financial Analysis (reads PDF)
# ----------------------------
analyze_financial_document = Task(
    description=(
        "Analyze the financial document located at {file_path} "
        "to address the user's query: {query}.\n"
        "Use the Financial Document Reader tool.\n"
        "Base your analysis strictly on document content."
    ),
    expected_output="Structured financial analysis report.",
    agent=financial_analyst,
    tools=[read_financial_document],
    async_execution=False,
)


# ----------------------------
# Investment (NO PDF tool)
# ----------------------------
investment_analysis = Task(
    description=(
        "Based ONLY on the previous financial analysis, "
        "provide investment insights for: {query}.\n"
        "Do NOT re-read the document."
    ),
    expected_output="Balanced, regulation-compliant investment advice.",
    agent=investment_advisor,
    tools=[],
    async_execution=False,
)


# ----------------------------
# Risk (NO PDF tool)
# ----------------------------
risk_assessment = Task(
    description=(
        "Based ONLY on the previous financial analysis, "
        "provide a comprehensive risk assessment for: {query}.\n"
        "Do NOT re-read the document."
    ),
    expected_output="Evidence-based risk assessment.",
    agent=risk_assessor,
    tools=[],
    async_execution=False,
)