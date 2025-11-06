FROM python:3.11-slim

# Setează directorul de lucru în container
WORKDIR /user_service

# Copiază doar requirements.txt inițial (pentru cache eficient)
COPY requirements.txt .

# Instalare pachete necesare (inclusiv gcc dacă ai dependențe native)
RUN apt-get update && apt-get install -y gcc libpq-dev python3-dev build-essential && apt-get clean

# Instalează dependențele
RUN pip install --no-cache-dir -r requirements.txt

# Copiază tot codul aplicației în container
COPY . .

# Rulează aplicația (presupunând că ai main.py cu FastAPI app)
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8002","--reload"]
