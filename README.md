# AI Support Ticket Automation

A LangChain project that processes customer support tickets through a structured multi-stage workflow using Python, LangChain, Google Gemini API and Pydantic.

> This is an educational application for learning LangChain fundamentals, not a production support system.

---

## 1. Project Overview

The application reads support tickets from a JSON file and processes each ticket through these stages:

| Stage | Name | Description |
|:-----:|------|-------------|
| 1 | Triage | Classify ticket category, priority and language |
| 2 | Routing | Send the ticket to a specialized analysis chain |
| 3 | Case Analysis | Extract category-specific details |
| 4 | Resolution | Decide what should happen next |
| 5 | Response | Generate a customer-facing reply based on the resolution |
| 6 | Final Output | Save the processed ticket as structured JSON |

---

## 2. Workflow

```text
Support Ticket
      |
      v
1. Ticket Triage
      |
      v
2. Routing (RunnableBranch)
      |
      +-- Billing Chain
      +-- Technical Chain
      +-- Account Chain
      +-- Cancellation/Refund Chain
      +-- Order/Delivery Chain
      +-- General Chain
      |
      v
3. Case Analysis
      |
      v
4. Resolution Decision
      |
      v
5. Response Generation
      |
      v
6. Final Structured Output
```

Each stage has one responsibility. For example, the response generator does not invent a new business decision. It follows the resolution determined in the previous stage.

---

## 3. LangChain Concepts Demonstrated

| Concept | Where Used |
|---------|------------|
| LLM | Google Gemini through LangChain |
| Prompt Templates | Prompt files loaded into `ChatPromptTemplate` |
| Structured Output | Triage, case analysis and resolution schemas |
| Routing | Category-based selection using `RunnableBranch` |
| Chains | Individual processing stages (`prompt \| llm`) |
| Runnables | Workflow composition and routing |
| Pydantic | Structured schemas in `src/schemas.py` |

---

## 4. Project Structure

```text
AI-SUPPORT-TICKET-AUTOMATION/
│
├── .env.example
├── .gitignore
├── README.md
├── pyproject.toml
├── uv.lock
├── main.py
│
├── data/
│   ├── support_tickets.json
│   └── output/
│
├── prompts/
│   ├── classification_prompt.txt
│   ├── case_analysis_prompt.txt
│   ├── resolution_prompt.txt
│   └── response_prompt.txt
│
└── src/
    ├── llm.py
    ├── schemas.py
    ├── chains.py
    └── workflow.py
```

### Main Components

| File | Responsibility |
|------|----------------|
| `src/llm.py` | Creates and configures the Google Gemini chat model |
| `src/schemas.py` | Defines Pydantic models for structured outputs |
| `src/chains.py` | Implements triage, routing, case analysis, resolution and response generation |
| `src/workflow.py` | Connects individual stages into a complete workflow |
| `main.py` | Loads tickets, executes the workflow and saves results |

---

## 5. Setup

### Step 1: Clone the repository

```bash
git clone <your-repo-url>
cd AI-SUPPORT-TICKET-AUTOMATION
```

### Step 2: Install uv

If uv is not installed:

```bash
pip install uv
```

### Step 3: Install project dependencies

```bash
uv sync
```

This installs the dependencies defined in `pyproject.toml` and uses `uv.lock` for reproducible installation.

### Step 4: Configure environment variables

Create a `.env` file in the project root and add your Google Gemini API key:

```env
GEMINI_API_KEY=your_gemini_api_key_here
```

Make sure the variable name matches the one configured in `src/llm.py`.

---

## 6. Run

From the project root:

```bash
uv run main.py
```

The application will:

- Load tickets from `data/support_tickets.json`
- Process each ticket through the LangChain workflow
- Classify and route tickets
- Perform category-specific case analysis
- Determine the recommended resolution
- Generate customer-facing responses
- Print processing progress in the terminal
- Save results to `data/output/support_ticket_results.json`

---

## 7. Example Output

### Terminal

```text
========================================
AI SUPPORT TICKET AUTOMATION
========================================

Processing ticket: TKT-1001
Category: billing
Priority: high
Routing to: Billing Chain
Resolution: escalate
Human Required: Yes

Processing ticket: TKT-1002
Category: technical
Priority: medium
Routing to: Technical Chain
Resolution: self_service
Human Required: No

========================================
Processing complete!
Results saved to:
data/output/support_ticket_results.json
========================================
```

### JSON Result (simplified)

```json
{
  "ticket_id": "TKT-1001",
  "customer_name": "Rahul Sharma",
  "category": "billing",
  "priority": "high",
  "language": "English",
  "resolution_type": "escalate",
  "recommended_action": "Send the case to billing for duplicate-charge verification.",
  "requires_human": true,
  "response": "Hi Rahul, thanks for reaching out..."
}
```

---

## 8. How to Explore the Code

A recommended learning path:

| Step | File / Folder | What you will learn |
|:----:|---------------|---------------------|
| 1 | `data/support_tickets.json` | The input data |
| 2 | `src/schemas.py` | Structured data and Pydantic models |
| 3 | `prompts/` | How instructions are given to the LLM |
| 4 | `src/chains.py` | How prompts and LLMs become chains |
| 5 | `src/workflow.py` | How individual stages connect |
| 6 | `src/llm.py` | Gemini model configuration |
| 7 | `main.py` | Run it and inspect the generated JSON output |
