# ============================
# tools.py
# ============================

import os
from crewai.tools import tool
from langchain_community.document_loaders import PyPDFLoader


# ============================
# 1️⃣ PDF Reader Tool
# ============================

@tool("Read Financial Document")
def read_data_tool(file_path: str) -> str:
    """
    Reads a financial PDF document and returns the full cleaned text.
    """

    try:
        if not os.path.exists(file_path):
            return f"File not found at path: {file_path}"

        loader = PyPDFLoader(file_path)
        docs = loader.load()

        full_report = ""

        for data in docs:
            content = data.page_content

            # Clean formatting
            while "\n\n" in content:
                content = content.replace("\n\n", "\n")

            full_report += content + "\n"

        return full_report.strip()

    except Exception as e:
        return f"Error reading financial document: {str(e)}"


# ============================
# 2️⃣ Investment Analysis Tool
# ============================

@tool("Investment Analysis Tool")
def analyze_investment_tool(financial_document_data: str) -> str:
    """
    Performs basic investment analysis on financial document text.
    """

    try:
        processed_data = financial_document_data.replace("  ", " ")

        # Simple placeholder logic
        if "revenue" in processed_data.lower():
            insight = "Revenue trends detected. Evaluate growth sustainability."
        else:
            insight = "No clear revenue trends identified."

        return f"Investment Analysis:\n{insight}"

    except Exception as e:
        return f"Error during investment analysis: {str(e)}"


# ============================
# 3️⃣ Risk Assessment Tool
# ============================

@tool("Risk Assessment Tool")
def create_risk_assessment_tool(financial_document_data: str) -> str:
    """
    Performs basic risk analysis on financial document text.
    """

    try:
        if "debt" in financial_document_data.lower():
            risk = "Debt exposure detected. Monitor leverage levels."
        else:
            risk = "No significant debt risk identified."

        return f"Risk Assessment:\n{risk}"

    except Exception as e:
        return f"Error during risk assessment: {str(e)}"