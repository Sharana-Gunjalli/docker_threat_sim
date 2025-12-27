FROM python:3.11-slim

WORKDIR /app
RUN pip install --no-cache-dir requests>=2.31

COPY generator.py /app/generator.py
CMD ["python", "generator.py"]
