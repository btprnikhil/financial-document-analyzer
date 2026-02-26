from fastapi import FastAPI, File, UploadFile, Form, HTTPException
import os
import uuid
import time

from crewai import Crew, Process
from agents import (
    financial_analyst,
    verifier,
    investment_advisor,
    risk_assessor
)
from task import (
    verification,
    analyze_financial_document,
    investment_analysis,
    risk_assessment
)

app = FastAPI(title="Financial Document Analyzer")

# -----------------------------
# Crew Runner
# -----------------------------
def run_crew(query: str, file_path: str):
    financial_crew = Crew(
        agents=[
            verifier,
            financial_analyst,
            investment_advisor,
            risk_assessor
        ],
        tasks=[
            verification,
            analyze_financial_document,
            investment_analysis,
            risk_assessment
        ],
        process=Process.sequential,
        verbose=False
    )

    result = financial_crew.kickoff(
        inputs={
            "query": query,
            "file_path": file_path
        }
    )

    if result is None:
        raise Exception("Crew returned None")

    output = getattr(result, "raw", None)
    if not output:
        output = str(result)

    if not output.strip():
        raise Exception("Crew returned empty response")

    return output

# -----------------------------
# Health Check
# -----------------------------
@app.get("/")
async def root():
    return {"message": "Financial Document Analyzer API is running"}


# -----------------------------
# Analyze Endpoint
# -----------------------------
@app.post("/analyze")
async def analyze_document(
    file: UploadFile = File(...),
    query: str = Form(default="Analyze this financial document for investment insights")
):
    file_id = str(uuid.uuid4())
    
    # FIX APPLIED HERE: Using absolute path to prevent tool-calling resolution errors
    file_path = os.path.abspath(f"data/financial_document_{file_id}.pdf")

    try:
        os.makedirs("data", exist_ok=True)

        # Save file
        with open(file_path, "wb") as f:
            content = await file.read()
            f.write(content)

        if not query or query.strip() == "":
            query = "Analyze this financial document for investment insights"

        # Small delay to avoid stacking TPM bursts
        time.sleep(1)

        response = run_crew(
            query=query.strip(),
            file_path=file_path
        )

        return {
            "status": "success",
            "query": query,
            "analysis": response,
            "file_processed": file.filename
        }

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Error processing financial document: {str(e)}"
        )

    finally:
        # Cleanup
        if os.path.exists(file_path):
            try:
                os.remove(file_path)
            except:
                pass


# -----------------------------
# Run Server
# -----------------------------
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)