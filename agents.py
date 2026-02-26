# ============================
# Importing libraries
# ============================

import os
from dotenv import load_dotenv
load_dotenv()

from crewai import Agent
from tools import read_data_tool

# ============================
# Initialize LLM Properly
# ============================

llm = "groq/llama-3.1-8b-instant"

# ============================
# Financial Analyst Agent
# ============================

financial_analyst = Agent(
    role="Senior Financial Analyst",
    goal="Analyze financial documents and provide realistic investment insights based on the query: {query}",
    verbose=True,
    memory=True,
    backstory="You are an experienced financial analyst.",
    tools=[read_data_tool],
    llm=llm,
    max_iter=1,
    allow_delegation=False
)

# ============================
# Risk Assessor Agent
# ============================

risk_assessor = Agent(
    role="Risk Assessment Specialist",
    goal="Evaluate the financial and market risks present in the document",
    verbose=True,
    memory=True,
    backstory=(
        "You specialize in identifying financial, operational, and market risks. "
        "You assess volatility, debt exposure, liquidity risk, and macroeconomic threats."
    ),
    llm=llm,
    max_iter=2,
    allow_delegation=False
)

# ============================
# Investment Advisor Agent
# ============================

investment_advisor = Agent(
    role="Investment Strategy Advisor",
    goal="Provide suitable investment strategies based on the financial analysis",
    verbose=True,
    memory=True,
    backstory=(
        "You are a certified investment advisor who creates diversified, realistic, "
        "and regulation-compliant investment strategies."
    ),
    llm=llm,
    max_iter=2,
    allow_delegation=False
)