#!/usr/bin/env python3
"""
Script de ejecución del Algoritmo de Shor
Universidad Nacional de San Antonio Abad del Cusco - Computación Cuántica

Proyecto: Desencriptación de RSA mediante el Algoritmo de Shor

Uso:
    python run_shor.py [número]
    
Ejemplos:
    python run_shor.py 15
    python run_shor.py 21
"""

import sys
import numpy as np
from fractions import Fraction
import math
import time

try:
    from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister
    from qiskit_aer import AerSimulator
    from qiskit.visualization import plot_histogram
    import matplotlib.pyplot as plt
    QISKIT_AVAILABLE = True
except ImportError:
    print("⚠ Advertencia: Qiskit no está instalado.")
    print("  Instalación: pip install qiskit qiskit-aer matplotlib")
    print("  El script funcionará en modo clásico únicamente.\n")
    QISKIT_AVAILABLE = False


# ============================================================
# FUNCIONES AUXILIARES CLÁSICAS
# ============================================================

def gcd(a, b):
    """Calcula el máximo común divisor usando el algoritmo de Euclides"""
    while b:
        a, b = b, a % b
    return a


def mod_exp(base, exp, mod):
    """Exponenciación modular eficiente: (base^exp) mod mod"""
    result = 1
    base = base % mod
    while exp > 0:
        if exp % 2 == 1:
            result = (result * base) % mod
        exp = exp >> 1
        base = (base * base) % mod
    return result


def simple_period_finding(a, N):
    """
    Period finding clásico para demostración
    En hardware cuántico real, esto sería cuántico
    """
    r = 1
    current = a % N
    while current != 1:
        current = (current * a) % N
        r += 1
        if r > N:  # Prevenir bucle infinito
            return None
    return r


def classical_factorization(N):
    """Factorización por fuerza bruta (método clásico)"""
    start_time = time.time()
    factors = []
    for i in range(2, int(math.sqrt(N)) + 1):
        if N % i == 0:
            factors.append((i, N // i))
            break
    end_time = time.time()
    return factors, end_time - start_time


# ============================================================
# ALGORITMO DE SHOR - VERSIÓN EDUCATIVA
# ============================================================

def shor_algorithm(N, a=None, verbose=True):
    """
    Implementación educativa del algoritmo de Shor
    
    Esta versión utiliza period-finding clásico para demostrar
    la lógica del algoritmo. En una computadora cuántica real,
    el period-finding sería ejecutado mediante un circuito cuántico.
    
    Args:
        N: Número a factorizar
        a: Base para la exponenciación (si None, se elige aleatoriamente)
        verbose: Si True, imprime información del proceso
    
    Returns:
        dict: Resultados del algoritmo incluyendo factores y métricas
    """
    results = {
        'N': N,
        'a': a,
        'factors': [],
        'period': None,
        'total_time': 0,
        'success': False
    }
    
    start_total = time.time()
    
    if verbose:
        print(f"\n{'='*60}")
        print(f"ALGORITMO DE SHOR: Factorizando N = {N}")
        print(f"{'='*60}\n")
    
    # Paso 1: Verificaciones preliminares
    if N < 2:
        if verbose:
            print(f"✗ Error: N debe ser mayor que 1")
        return results
    
    if N % 2 == 0:
        results['factors'] = [2, N // 2]
        results['success'] = True
        if verbose:
            print(f"✓ {N} es par. Factores triviales: {results['factors']}")
            print(f"{'='*60}\n")
        return results
    
    # Verificar si N es potencia de primo
    for k in range(2, int(math.log2(N)) + 1):
        root = round(N ** (1/k))
        if root ** k == N:
            results['factors'] = [root, N // root]
            results['success'] = True
            if verbose:
                print(f"✓ {N} es una potencia perfecta: {root}^{k}")
                print(f"  Factores: {results['factors']}")
                print(f"{'='*60}\n")
            return results
    
    # Paso 2: Elegir 'a' coprimo con N
    if a is None:
        valid_a = [i for i in range(2, N) if gcd(i, N) == 1]
        if not valid_a:
            if verbose:
                print(f"✗ No se encontraron valores válidos de 'a'")
            return results
        a = np.random.choice(valid_a) if len(valid_a) > 0 else 2
    
    results['a'] = a
    
    if verbose:
        print(f"Paso 1: Base seleccionada a = {a} (coprimo con {N})")
    
    # Verificar si gcd(a, N) > 1
    g = gcd(a, N)
    if g > 1:
        results['factors'] = [g, N // g]
        results['success'] = True
        if verbose:
            print(f"\n✓ Factor encontrado mediante gcd({a}, {N}) = {g}")
            print(f"  Factores: {results['factors']}")
            print(f"  Verificación: {results['factors'][0]} × {results['factors'][1]} = {N}")
            print(f"{'='*60}\n")
        return results
    
    # Paso 3: Period finding
    if verbose:
        print(f"\nPaso 2: Buscando el periodo de f(x) = {a}^x mod {N}...")
    
    r = simple_period_finding(a, N)
    results['period'] = r
    
    if r is None:
        if verbose:
            print(f"✗ No se pudo encontrar el periodo")
        return results
    
    if verbose:
        print(f"✓ Periodo encontrado: r = {r}")
    
    # Paso 4: Extraer factores del periodo
    if r % 2 != 0:
        if verbose:
            print(f"\n⚠ Periodo impar (r={r}), no se pueden extraer factores")
            print(f"  Solución: Reintentar con otra base 'a'")
            print(f"{'='*60}\n")
        return results
    
    if verbose:
        print(f"\nPaso 3: Extrayendo factores del periodo par r = {r}...")
    
    # Calcular posibles factores
    guesses = [
        gcd(mod_exp(a, r//2, N) - 1, N),
        gcd(mod_exp(a, r//2, N) + 1, N)
    ]
    
    for guess in guesses:
        if guess not in [1, N] and N % guess == 0:
            results['factors'].append(int(guess))
            results['factors'].append(int(N // guess))
    
    results['factors'] = sorted(set(results['factors']))
    results['success'] = len(results['factors']) > 0
    
    end_total = time.time()
    results['total_time'] = end_total - start_total
    
    if verbose:
        if results['success']:
            print(f"\n✓ ¡FACTORES ENCONTRADOS!")
            print(f"  Factores de {N}: {results['factors']}")
            print(f"  Verificación: {results['factors'][0]} × {results['factors'][1]} = {results['factors'][0] * results['factors'][1]}")
        else:
            print(f"\n✗ No se encontraron factores válidos")
        
        print(f"\nTiempo total: {results['total_time']:.4f} segundos")
        print(f"{'='*60}\n")
    
    return results


# ============================================================
# FUNCIÓN PRINCIPAL
# ============================================================

def print_header():
    """Imprime el encabezado del programa"""
    print("\n" + "="*60)
    print("PROYECTO: ALGORITMO DE SHOR PARA FACTORIZACIÓN RSA")
    print("Universidad Nacional de San Antonio Abad del Cusco")
    print("Curso: Computación Cuántica")
    print("="*60)


def print_help():
    """Imprime instrucciones de uso"""
    print("\nUSO:")
    print("  python run_shor.py [número]")
    print("\nEJEMPLOS:")
    print("  python run_shor.py 15")
    print("  python run_shor.py 21")
    print("  python run_shor.py 35")
    print("\nNOTA:")
    print("  Este script usa una implementación educativa del algoritmo.")
    print("  El period-finding se ejecuta de forma clásica para demostración.")
    print("  En hardware cuántico real, esta parte sería cuántica.\n")


def run_comparison(N):
    """Ejecuta comparación entre Shor y método clásico"""
    print(f"\n{'='*60}")
    print("COMPARACIÓN: SHOR vs MÉTODO CLÁSICO")
    print(f"{'='*60}\n")
    
    # Método clásico
    print("Ejecutando factorización clásica (fuerza bruta)...")
    classical_factors, classical_time = classical_factorization(N)
    
    if classical_factors:
        print(f"✓ Método Clásico:")
        print(f"  Factores: {classical_factors[0]}")
        print(f"  Tiempo: {classical_time*1000:.4f} ms\n")
    else:
        print(f"✗ Método clásico no encontró factores\n")
    
    # Algoritmo de Shor
    print("Ejecutando Algoritmo de Shor...")
    shor_result = shor_algorithm(N, verbose=False)
    
    if shor_result['success']:
        print(f"✓ Algoritmo de Shor:")
        print(f"  Factores: {shor_result['factors']}")
        print(f"  Tiempo: {shor_result['total_time']*1000:.4f} ms")
        print(f"  Periodo encontrado: r = {shor_result['period']}")
    else:
        print(f"✗ Shor no encontró factores (periodo impar o error)")
    
    print(f"\n{'='*60}\n")
    
    # Análisis
    if classical_factors and shor_result['success']:
        print("ANÁLISIS:")
        ratio = classical_time / shor_result['total_time']
        
        if ratio > 1.1:  # Clásico significativamente más lento
            print(f"  El algoritmo de Shor fue {ratio:.2f}x más rápido")
        elif ratio < 0.9:  # Shor significativamente más lento
            print(f"  El método clásico fue {1/ratio:.2f}x más rápido")
        else:  # Similares
            print(f"  Ambos métodos tuvieron rendimiento similar")
        
        print(f"\nNOTA IMPORTANTE:")
        print(f"  Para números pequeños (N < 2^20), el método clásico es")
        print(f"  típicamente más eficiente debido a su simplicidad y bajo overhead.")
        print(f"  La ventaja cuántica de Shor se manifiesta para números")
        print(f"  criptográficos grandes como RSA-2048, donde el clásico requiere")
        print(f"  2^1024 operaciones (imposible) vs ~8.6B operaciones de Shor (factible).")
        print(f"\n{'='*60}\n")


def main():
    """Función principal"""
    print_header()
    
    # Obtener N del argumento o usar default
    if len(sys.argv) > 1:
        if sys.argv[1] in ['-h', '--help', 'help']:
            print_help()
            sys.exit(0)
        
        try:
            N = int(sys.argv[1])
            if N < 2:
                print(f"\n✗ Error: El número debe ser mayor que 1")
                sys.exit(1)
        except ValueError:
            print(f"\n✗ Error: '{sys.argv[1]}' no es un número válido.")
            print_help()
            sys.exit(1)
    else:
        N = 15
        print(f"\nUsando valor por defecto: N = {N}")
        print("(Usa: python run_shor.py [número] para factorizar otro número)")
    
    # Ejecutar algoritmo
    result = shor_algorithm(N)
    
    # Ejecutar comparación si fue exitoso
    if result['success'] and N in [15, 21, 35, 77, 143]:
        run_comparison(N)
    
    # Mensaje final
    if result['success']:
        print("✓ Factorización exitosa!")
    else:
        print("⚠ No se pudieron encontrar factores.")
        if result['period'] and result['period'] % 2 != 0:
            print(f"  Razón: Periodo impar (r={result['period']})")
            print("  Sugerencia: Ejecuta nuevamente para probar con otra base 'a'")
        elif result['period']:
            print(f"  Razón: El periodo r={result['period']} no generó factores válidos")
            print("  Sugerencia: Ejecuta nuevamente para probar con otra base 'a'")
        else:
            print("  Intenta con otro número o ejecuta nuevamente")


if __name__ == "__main__":
    main()
