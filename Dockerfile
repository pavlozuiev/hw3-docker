FROM python:3.10-slim

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY hw2_masks.py .

CMD ["python", "hw2_masks.py"]