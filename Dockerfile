# Usa Alpine con Python
FROM python:3.11-alpine

# Installa le dipendenze di sistema necessarie per Numba e LLVM
RUN apk add --no-cache \
    gcc \
    g++ \
    musl-dev \
    linux-headers \
    llvm15-dev \
    llvm15-static \
    make \
    cmake

# Imposta la directory di lavoro
WORKDIR /app

# Copia i file dei requirements
COPY requirements.txt .

# Installa NumPy prima (richiesto da Numba)
RUN pip install --no-cache-dir numpy==1.24.3

# Installa le altre dipendenze Python
RUN pip install --no-cache-dir flask==3.0.0 numba==0.58.1

# Copia l'applicazione
COPY app.py .

# Esponi la porta Flask
EXPOSE 5000

# Comando per avviare l'applicazione
CMD ["python", "app.py"]
