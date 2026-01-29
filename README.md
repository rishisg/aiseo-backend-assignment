# AI Role Assignment — SEO Article Generator (Backend Service)

## Aim of the Project
Build an agent-based backend service that generates **SEO-optimized, publish-ready articles** for a given topic.  
The system analyzes SERP-style data, extracts common themes, builds an outline that matches search intent, generates a structured Markdown article, and validates SEO constraints programmatically.

> **Note:**  
> The core service is **framework-agnostic** and **test-driven**.  
> **FastAPI** is included only as an **optional thin HTTP layer** for demonstration and easier reviewer testing.

---

## Tech Stack
- **Python 3.11**
- **FastAPI** (optional demo interface)
- **Uvicorn** (ASGI server)
- **Pydantic v2** (structured data models and validation)
- **Pytest** (test coverage)

---

## Architecture Overview

### Agent-Based Design (Single Responsibility)
The system follows a clean **agent-based architecture**, where each component has one clear responsibility.

- **SerpAnalyzerAgent**  
  Fetches SERP-style results (mocked offline by default) and extracts common themes and topics.

- **OutlinePlannerAgent**  
  Converts extracted themes into a structured outline aligned with search intent.

- **ContentGeneratorAgent**  
  Generates:
  - SEO metadata (title tag, meta description)
  - Keyword analysis (primary and secondary keywords)
  - Markdown article with proper heading hierarchy

- **SEOValidatorAgent**  
  Validates SEO constraints and returns pass/fail status, score, and feedback.

### Service Orchestrator
- **ArticleGenerator** (`app/services/generator.py`)  
  Orchestrates the full pipeline:
  SERP → Themes → Outline → Metadata & Keywords → Markdown → Validation → Response

### Optional HTTP Layer
- **FastAPI** (`app/main.py`)
  - `GET /health`
  - `POST /generate`

> Core business logic does **not** depend on FastAPI and can be executed directly.

---

## End-to-End Workflow
1. Receive input:
   - `topic`
   - `target_word_count`
   - `language`
2. Analyze SERP data (rank, URL, title, snippet)
3. Extract common themes and subtopics
4. Generate article outline (H1, H2, FAQs)
5. Generate content:
   - SEO metadata
   - Keyword analysis
   - Markdown article
6. Add linking strategy:
   - Internal links (3–5)
   - External references (2–4)
7. Validate SEO constraints
8. Return structured, publish-ready output

---

## Project Structure
 
aiseo-assignment/
├─ app/
│ ├─ main.py # Optional FastAPI demo interface
│ ├─ core/
│ │ ├─ config.py # Environment-based configuration
│ │ └─ logging.py # Logging setup
│ ├─ models/
│ │ └─ schemas.py # Pydantic request/response models
│ ├─ agents/
│ │ ├─ serp_agent.py # SERP mock and theme extraction
│ │ ├─ outline_agent.py # Outline generation
│ │ ├─ content_agent.py # Metadata, keywords, markdown generation
│ │ └─ seo_validator.py # SEO validation logic
│ └─ services/
│ └─ generator.py # Pipeline orchestrator
├─ tests/
│ ├─ conftest.py # Pytest configuration
│ └─ test_seo_validator.py # End-to-end validation test
├─ requirements.txt
├─ pyproject.toml
└─ README.md

---

## Dependency and Build Configuration

### requirements.txt
All dependencies are **explicitly pinned** to ensure reproducible installs during review.

Includes:
- FastAPI and Uvicorn for the optional API layer
- Pydantic v2 for structured data validation
- Pytest for automated testing

### pyproject.toml
Minimal modern Python packaging configuration:
- Uses `setuptools` as build backend
- Supports `pip install -e .`
- Only the `app` package is included intentionally

---

## How to Run and Test the Project

### Step 1: Create Virtual Environment
Create and activate a virtual environment:

python -m venv .venv
..venv\Scripts\Activate.ps1

### Step 2: Install Dependencies
Install required dependencies and install the project in editable mode:

pip install -r requirements.txt
pip install -e .

### Step 3: Run Tests
Run the test suite to verify that the full pipeline works correctly:

pytest -q

### Expected output:
1 passed in ...

Note: This confirms that the generation and validation pipeline works correctly.

---

## Running the FastAPI Demo (Optional)

### Start the Server
Run the FastAPI application using Uvicorn:

uvicorn app.main:app --reload

### Open Swagger UI
http://127.0.0.1:8000/docs


### Health Check
GET /health  

Response:
{"status": "ok"}


### Generate SEO Article Endpoint
POST /generate  

Request body example:

{
"topic": "Best productivity tools for remote teams",
"target_word_count": 1500,
"language": "en"
}


---

## Example: Input → Output

### Input

{
"topic": "Best productivity tools for remote teams",
"target_word_count": 1500,
"language": "en"
}


### Output Includes
- Article Markdown with H1 and H2 headings
- SEO metadata (title tag and meta description)
- Keyword analysis (primary and secondary)
- Internal link suggestions
- External references
- SEO validation results (score, warnings, suggestions)

---

## Design Decisions
- Deterministic SERP mock avoids external API failures and ensures stable evaluation
- Agent-based architecture improves clarity, testability, and extensibility
- Pydantic enforces strict, programmatically valid outputs
- FastAPI is optional and added only for demonstration

---

## Notes
The Markdown generator pads content deterministically to approach the target word count.  
In a production system, this module is the natural place to integrate an LLM, quality scoring, and revision loops without changing the architecture.
