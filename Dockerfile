FROM python:3.13-slim-trixie

COPY . /app
WORKDIR /app

# Install system dependencies required for python-ldap and other packages
RUN apt-get update && apt-get install -y \
    gcc \
    build-essential \
    libldap2-dev \
    libsasl2-dev \
    libssl-dev \
    curl \
    && rm -rf /var/lib/apt/lists/*

RUN pip install --upgrade pip
RUN pip install -r requirements.txt

EXPOSE 8081
HEALTHCHECK CMD curl --fail http://localhost:8081/_stcore/health

CMD ["python", "main.py"]