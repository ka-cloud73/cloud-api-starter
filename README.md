

#Cloud API Starter (FastAPI)

##Run

´´´bash
------------------------------------
python3 -m venv .venv

source .venv/bin/activate

python -m pip install -U pip

python -m pip install fastapi uvicorn[standard]

uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
------------------------------------

--------------------
Endpoints
-------------------------------
GET `/health` -> 	HEALTH check

GET /hello?name=..." ->		Returns a greeting message

Docs: https:/localhost:8000/docs
-----------------------------------
