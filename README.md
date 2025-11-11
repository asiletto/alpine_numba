# Flask + Numba Docker Demo

Applicazione Flask che dimostra l'uso di Numba per l'ottimizzazione delle performance su Alpine Linux.

## Contenuto

- **Dockerfile**: Immagine Docker basata su Alpine Linux con Numba
- **app.py**: Applicazione Flask con esempi di codice ottimizzato con Numba
- **requirements.txt**: Dipendenze Python

## Funzionalita'

L'applicazione fornisce endpoint per confrontare le performance di:
1. Calcolo di Pi usando il metodo Monte Carlo
2. Calcolo dei numeri di Fibonacci

Ogni benchmark confronta la versione Python pura con quella ottimizzata con Numba JIT.

## Build e Avvio

### Build dell'immagine Docker

```bash
docker build -t flask-numba-app .
```

### Avvio del container

```bash
docker run -p 5000:5000 flask-numba-app
```

## Utilizzo

### Endpoint disponibili

1. **Home**: `http://localhost:5000/`
   - Informazioni sugli endpoint disponibili

2. **Info**: `http://localhost:5000/info`
   - Versioni di Numba e NumPy installate

3. **Benchmark Pi**: `http://localhost:5000/benchmark/pi/<samples>`
   - Esempio: `http://localhost:5000/benchmark/pi/1000000`
   - Calcola pi usando Monte Carlo con il numero di campioni specificato

4. **Benchmark Fibonacci**: `http://localhost:5000/benchmark/fibonacci/<n>`
   - Esempio: `http://localhost:5000/benchmark/fibonacci/1000000`
   - Calcola l'n-esimo numero di Fibonacci

### Esempio di risposta

```json
{
  "samples": 1000000,
  "results": {
    "python": {
      "pi_estimate": 3.141234,
      "time_seconds": 0.523
    },
    "numba": {
      "pi_estimate": 3.141876,
      "time_seconds": 0.045
    }
  },
  "speedup": "11.62x",
  "performance_gain": "1062.0%"
}
```

## Note Tecniche

- **Alpine Linux**: Sistema operativo leggero
- **Numba**: JIT compiler che traduce Python in codice macchina ottimizzato
- **LLVM**: Richiesto da Numba per la compilazione
- Il primo run di una funzione Numba include il tempo di compilazione (warm-up)

## Limitazioni

- Numero massimo di campioni: 10.000.000 (per evitare timeout)
- Numba richiede funzioni compatibili con il mode `nopython`
