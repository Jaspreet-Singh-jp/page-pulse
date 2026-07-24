# Page Pulse - Advanced URL Auditor

Page Pulse is an enterprise-ready, high-performance web auditing tool. It fetches any target URL, parses its DOM structure, and evaluates key SEO, accessibility, and performance metrics in real time.

Built for the **Digital Heroes SDE Qualification Task**.

---

## 🛠️ Tech Stack
* **Backend:** Python 3.11+, FastAPI, Uvicorn
* **HTML Engine:** BeautifulSoup4, Requests
* **Frontend:** HTML5, Fetch API, Tailwind CSS, LocalStorage
* **Testing:** Pytest, HTTPX

---

## 🚀 Local Setup Instructions

1. **Clone the repository:**
   ```bash
   git clone <YOUR_GITHUB_REPO_URL>
   cd page_pulse

1. Create and activate a virtual environment:
    # Windows
    python -m venv venv
    venv\Scripts\activate

    # macOS/Linux
    python3 -m venv venv
    source venv/bin/activate

2. Install dependencies:
    pip install -r requirements.txt

3. Run the local development server:
    uvicorn main:app --reload
    
    Open http://127.0.0.1:8000 in your web browser.

4. Run test suite:
    pytest

## 📡 API Contract
Endpoint: POST /api/audit
Request Body (application/json):
{
    "url": "[https://www.google.com](https://www.google.com)"
}
    
Success Response (200 OK):
{
  "url": "[https://www.google.com/](https://www.google.com/)",
  "status_code": 200,
  "response_time_ms": 1547.33,
  "title": "Google",
  "meta_description": "No meta description found",
  "h1_count": 0,
  "images_missing_alt": 6,
  "total_images": 7,
  "word_count": 68,
  "health_score": 60,
  "recommendations": [
    "❌ Missing Meta Description. Add a meta description under 160 characters to boost search CTR.",
    "❌ Missing H1 tag. Include exactly one heading for proper document structure."
  ]
}

## 3 Key Architectural & Design Decisions
## 1. FastAPI over Django/Flask:

    FastAPI was chosen for its asynchronous capabilities, Pydantic type validation, and minimal boilerplate. It automatically generates API documentation and enforces   
    strict request/response schemas, ensuring high API design standards.

## 2. Algorithmic Health Scoring & DOM Cleaning:

    Rather than performing a naive regex count on raw HTML, the scraper strips all non-visible structural tags (<script>, <style>) before extracting text to ensure word  
    count accuracy. It then pipes the extracted metrics through an algorithmic scoring engine to return actionable SEO and accessibility recommendations (e.g., punishing 
    missing alt text or slow response times).

## 3. Multi-Tenant Data Privacy via LocalStorage & Client-Side JSON Export:
    To provide an enterprise-grade user experience without enforcing a database login architecture, the frontend utilizes browser localStorage to save "Recent Audits".   
    This guarantees multi-tenant data privacy, as User A's history is physically isolated from User B's browser cache. Additionally, a client-side JSON export feature 
    was engineered to allow data portability.

# AI Usage Statement:
AI assistance was utilised during the architecture phase to assist in drafting modern Tailwind CSS component layouts, scaffolding initial pytest assertions, and optimising regex edge cases for DOM stripping. Following generation, all Python code was manually refactored, type-annotated, tested against edge case timeouts, and wrapped in strict FastAPI exception handlers. AI was also utilised to architect the client-side localStorage array logic to ensure secure multi-tenant data isolation.
