FROM python:3.12-slim

RUN apt-get update \
    && apt-get install -y --no-install-recommends fonts-dejavu-core \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

RUN pip install --no-cache-dir Pillow pytest pytest-cov

COPY . /app

CMD ["python3", "-m", "unittest", "discover", "-s", "tests", "-v"]
