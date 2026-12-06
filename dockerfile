
FROM python:3.13-slim

WORKDIR /app

ARG ENV

COPY requirements.txt requirements-dev.txt ./

RUN if [ "$ENV" = "development" ]; then \
    pip install --no-cache-dir -r requirements-dev.txt; \
    else \
    pip install --no-cache-dir -r requirements.txt; \
    fi

COPY . .

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "4000"]