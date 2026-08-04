CLOUD OPS HEALTH DASHBOARD API — DEMO SETUP
=====================================================

This is the demo API used in FastAPI Series Episode 1
("What is an API and Intro to FastAPI").

Requirements:
- Python 3.10 or higher (required by recent FastAPI releases)

Setup steps:

1. Create a project folder and place main.py inside it.

2. (Recommended) Create and activate a virtual environment:
   python -m venv venv
   source venv/bin/activate      (Mac/Linux)
   venv\Scripts\activate         (Windows)

3. Install FastAPI with the standard extras (includes the dev server):
   pip install "fastapi[standard]"

4. Run the API in development mode:
   fastapi dev main.py

5. The terminal will show a local server address, typically:
   http://127.0.0.1:8000

6. Try these routes in your browser:
   http://127.0.0.1:8000/          -> welcome message
   http://127.0.0.1:8000/status    -> plain text status
   http://127.0.0.1:8000/servers   -> JSON list of demo servers
   http://127.0.0.1:8000/docs      -> auto-generated interactive API docs (Swagger UI)

That last route, /docs, is one of FastAPI's signature features —
you get fully interactive API documentation for free, with zero
extra setup.
