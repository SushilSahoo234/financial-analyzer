from crewai import Task
from agents import financial_analyst


# ================================
# Task 1: Financial Analysis
# ================================


analyze_financial_document = Task(
    description="""
You MUST first use the tool named "Read Financial Document" 
to read the document located at {file_path}.

After receiving the document text from the tool,
perform analysis yourself. Do NOT call any other tools.

Provide:
- Key financial metrics
- Trends
- Risks
- Executive summary

User query: {query}
""",
    expected_output="""
Structured financial analysis including:
- Bullet-point metrics
- Trend insights
- Risk assessment
- Summary
""",
    agent=financial_analyst,
    async_execution=False,
)


# ================================
# Task 2: Investment Analysis
# ================================

investment_analysis = Task(
    description="""
Using the data from the financial document at {file_path},
provide investment recommendations.

Base your reasoning strictly on extracted financial data.

User query: {query}
""",
    expected_output="""
- Practical investment advice
- Data-backed reasoning
- Short-term vs long-term view
""",
    agent=financial_analyst,
    async_execution=False,
)


# ================================
# Task 3: Risk Assessment
# ================================

risk_assessment = Task(
    description="""
Using the financial document at {file_path},
identify key financial and market risks.

Provide:

- Risk categories
- Impact explanation
- Possible mitigation strategies

User query: {query}
""",
    expected_output="""
- List of risks
- Impact analysis
- Suggested mitigation
""",
    agent=financial_analyst,
    async_execution=False,
)


# ================================
# Task 4: Verification
# ================================

verification = Task(
    description="""
Use the "Read Financial Document" tool to check the document at {file_path}.

Determine whether it is a financial document.

User query: {query}
""",
    expected_output="""
- Yes/No answer
- Justification based on document content
""",
    agent=financial_analyst,
    async_execution=False,
)