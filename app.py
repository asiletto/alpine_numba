from flask import Flask, jsonify
import numba
from numba import jit
import numpy as np
import time

app = Flask(__name__)

# Funzione senza Numba
def monte_carlo_pi_python(samples):
    """Calcola pi usando Monte Carlo senza ottimizzazione"""
    inside = 0
    for _ in range(samples):
        x = np.random.random()
        y = np.random.random()
        if x*x + y*y <= 1.0:
            inside += 1
    return 4.0 * inside / samples

# Funzione con Numba JIT
@jit(nopython=True)
def monte_carlo_pi_numba(samples):
    """Calcola pi usando Monte Carlo con ottimizzazione Numba"""
    inside = 0
    for _ in range(samples):
        x = np.random.random()
        y = np.random.random()
        if x*x + y*y <= 1.0:
            inside += 1
    return 4.0 * inside / samples

# Calcolo di Fibonacci senza Numba
def fibonacci_python(n):
    """Calcola il numero di Fibonacci senza ottimizzazione"""
    if n < 2:
        return n
    a, b = 0, 1
    for _ in range(n-1):
        a, b = b, a + b
    return b

# Calcolo di Fibonacci con Numba
@jit(nopython=True)
def fibonacci_numba(n):
    """Calcola il numero di Fibonacci con ottimizzazione Numba"""
    if n < 2:
        return n
    a, b = 0, 1
    for _ in range(n-1):
        a, b = b, a + b
    return b

@app.route('/')
def home():
    """Pagina principale con informazioni sull'API"""
    return jsonify({
        "message": "Flask + Numba Demo API",
        "endpoints": {
            "/": "Questa pagina",
            "/info": "Informazioni su Numba",
            "/benchmark/pi/<samples>": "Benchmark Monte Carlo per calcolare pi",
            "/benchmark/fibonacci/<n>": "Benchmark calcolo Fibonacci"
        }
    })

@app.route('/info')
def info():
    """Informazioni sulla versione di Numba"""
    return jsonify({
        "numba_version": numba.__version__,
        "numpy_version": np.__version__,
        "python_version": "3.11"
    })

@app.route('/benchmark/pi/<int:samples>')
def benchmark_pi(samples):
    """
    Confronta le performance di calcolo di pi con e senza Numba
    Esempio: /benchmark/pi/1000000
    """
    if samples > 10000000:
        return jsonify({"error": "Numero di campioni troppo alto (max 10000000)"}), 400

    # Warm-up per Numba (prima compilazione)
    monte_carlo_pi_numba(1000)

    # Benchmark Python puro
    start = time.time()
    pi_python = monte_carlo_pi_python(samples)
    time_python = time.time() - start

    # Benchmark Numba
    start = time.time()
    pi_numba = monte_carlo_pi_numba(samples)
    time_numba = time.time() - start

    speedup = time_python / time_numba if time_numba > 0 else 0

    return jsonify({
        "samples": samples,
        "results": {
            "python": {
                "pi_estimate": float(pi_python),
                "time_seconds": time_python
            },
            "numba": {
                "pi_estimate": float(pi_numba),
                "time_seconds": time_numba
            }
        },
        "speedup": f"{speedup:.2f}x",
        "performance_gain": f"{((speedup - 1) * 100):.1f}%"
    })

@app.route('/benchmark/fibonacci/<int:n>')
def benchmark_fibonacci(n):
    """
    Confronta le performance di calcolo Fibonacci con e senza Numba
    Esempio: /benchmark/fibonacci/1000000
    """
    if n > 10000000:
        return jsonify({"error": "Numero troppo alto (max 10000000)"}), 400

    # Warm-up per Numba
    fibonacci_numba(100)

    # Benchmark Python puro
    start = time.time()
    result_python = fibonacci_python(n)
    time_python = time.time() - start

    # Benchmark Numba
    start = time.time()
    result_numba = fibonacci_numba(n)
    time_numba = time.time() - start

    speedup = time_python / time_numba if time_numba > 0 else 0

    return jsonify({
        "n": n,
        "results": {
            "python": {
                "result": int(result_python),
                "time_seconds": time_python
            },
            "numba": {
                "result": int(result_numba),
                "time_seconds": time_numba
            }
        },
        "speedup": f"{speedup:.2f}x",
        "performance_gain": f"{((speedup - 1) * 100):.1f}%"
    })

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
