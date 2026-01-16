FROM python:3.11-slim
WORKDIR /app
COPY ./app /app/app
RUN pip install --no-cache-dir fastapi uvicorn httpx
ENV PYTHONUNBUFFERED=1
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000", "--reload"]
