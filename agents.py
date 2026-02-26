import os
from dotenv import load_dotenv
load_dotenv()

from crewai import Agent
from langchain_groq import ChatGroq
from tools import read_financial_document


# LLM Configuration


llm = ChatGroq(
    # The "groq/" prefix MUST be inside the string!
    model="groq/llama-3.3-70b-versatile", 
    temperature=0.2,
    api_key=os.getenv("GROQ_API_KEY"),
    max_tokens=800 
)


# Senior Financial Analyst


financial_analyst = Agent(
    role="Senior Financial Analyst",
    goal=(
        "Provide accurate, data-driven financial analysis based strictly "
        "on the uploaded document and the user's query: {query}. "
        "Do not fabricate information. Clearly state assumptions and "
        "flag missing or unclear data."
    ),
    verbose=False,             # reduce token overhead
    memory=False,
    backstory=(
        "You are a seasoned financial analyst with 20 years of experience "
        "in investment banking and corporate finance. "
        "You provide structured, compliance-oriented, evidence-based insights."
    ),
    tools=[read_financial_document],
    llm=llm,
    max_iter=3,
    max_rpm=5,
    allow_delegation=False
)


# Financial Document Verifier


verifier = Agent(
    role="Financial Document Verifier",
    goal=(
        "Determine whether the uploaded file is a legitimate financial report. "
        "Look for financial statements, structured data, ratios, and accounting terminology. "
        "Clearly state if it is not a financial document."
    ),
    verbose=False,
    memory=False,
    backstory=(
        "You are a compliance-focused financial auditor experienced in validating "
        "corporate reports and regulatory filings."
    ),
    llm=llm,
    max_iter=3,     # verifier doesn't need 2 iterations
    max_rpm=5,
    allow_delegation=False
)


# Investment Advisor


investment_advisor = Agent(
    role="Investment Advisor",
    goal=(
        "Based strictly on the financial document, provide balanced and "
        "regulation-compliant investment insights. Avoid speculation. "
        "Disclose limitations clearly."
    ),
    verbose=False,
    memory=False,
    backstory=(
        "You are a CFA-certified investment advisor specializing in "
        "risk-adjusted portfolio recommendations grounded in financial data."
    ),
    llm=llm,
    max_iter=3,
    max_rpm=5,
    allow_delegation=False
)

# -----------------------------
# Risk Assessment Specialist
# -----------------------------

risk_assessor = Agent(
    role="Risk Assessment Specialist",
    goal=(
        "Provide a structured, evidence-based risk analysis using "
        "standard financial risk methodologies (ratio analysis, stress testing, "
        "liquidity risk, leverage risk). Base conclusions strictly on document data."
    ),
    verbose=False,
    memory=False,
    backstory=(
        "You are a quantitative risk professional experienced in Basel III "
        "frameworks and financial stress testing."
    ),
    llm=llm,
    max_iter=3,
    max_rpm=5,
    allow_delegation=False
)

summary_agent = Agent(
    role="Financial Report Summarizer",
    goal=(
        "Summarize the financial document clearly and concisely. "
        "Extract only key financial data, revenue, profit, debt, "
        "cash flow, risks, and major financial statements."
    ),
    verbose=False,
    memory=False,
    backstory="You specialize in compressing large financial documents into structured summaries.",
    tools=[read_financial_document],
    llm=llm,
    max_iter=1,
    allow_delegation=False
)