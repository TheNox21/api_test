# api_test

A small, testable FastAPI service with automated tests and a production-friendly run configuration.

What’s included:
- FastAPI app with endpoints: GET /, GET /health, POST /echo
- Pytest test suite (async) covering all endpoints
- Supervisor config to run the API as a managed service
- Requirements and minimal tooling config (pytest via pyproject)

Requirements:
- Python 3.10+ (tested in this sandbox)

Local setup:
1) Create a virtual environment and install dependencies
   
   python3 -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt supervisor

2) Run tests
   
   pytest -q

3) Run the API using Supervisor (recommended for this sandbox)
   
   supervisord -c supervisord.conf
   # Check status
   supervisorctl -c supervisord.conf status

The API will be available on http://localhost:8000

Endpoints:
- GET /health -> {"status": "ok"}
- GET / -> {"message": "Welcome to API Test Service"}
- POST /echo  body: {"message": "hello"} -> {"echo": "hello"}

Project layout:
- src/app/main.py           FastAPI app
- tests/test_app.py         Pytest tests
- supervisord.conf          Supervisor configuration
- requirements.txt          Dependencies
- pyproject.toml            Pytest options and basic tooling config
