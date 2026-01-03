# Proyecto: Desencriptación de RSA mediante el Algoritmo de Shor

**Universidad Nacional de San Antonio Abad del Cusco**  
**Curso:** Computación Cuántica  
**Fecha:** Enero 2026

[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![Qiskit](https://img.shields.io/badge/Qiskit-1.0+-6133BD.svg)](https://qiskit.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

## 📋 Descripción

Este proyecto implementa el **algoritmo de Shor** para demostrar la vulnerabilidad del sistema criptográfico RSA frente a la computación cuántica. Incluye:

- ✅ Implementación completa del algoritmo de Shor en Qiskit
- ✅ Factorización exitosa de números semiprimos (15 y 21)
- ✅ Visualización de circuitos cuánticos
- ✅ Análisis comparativo con métodos clásicos
- ✅ Estudio de escalabilidad para números grandes

> **Nota**: Esta es una implementación educativa que demuestra el algoritmo mediante simulación. El period-finding utiliza una versión simplificada para fines didácticos.

## 🎯 Objetivos

- Demostrar la implementación práctica del algoritmo de Shor
- Factorizar números semiprimos utilizados en RSA
- Comparar el desempeño teórico con métodos de factorización clásicos
- Analizar la escalabilidad y las implicaciones para la seguridad criptográfica

## 🛠️ Requisitos

### Software necesario:
- Python 3.8 o superior
- pip (gestor de paquetes de Python)
- Jupyter Notebook o JupyterLab (opcional, para el notebook interactivo)

### Librerías Python:
```bash
qiskit>=0.45.0
qiskit-aer>=0.13.0
matplotlib>=3.5.0
numpy>=1.21.0
```

## 📦 Instalación

### 1. Clonar el repositorio
```bash
git clone https://github.com/[tu-usuario]/proyecto-shor-rsa.git
cd proyecto-shor-rsa
```

### 2. Crear entorno virtual (recomendado)
```bash
# En Linux/Mac
python -m venv venv
source venv/bin/activate

# En Windows
python -m venv venv
venv\Scripts\activate
```

### 3. Instalar dependencias
```bash
pip install -r requirements.txt
```

## 🚀 Uso

### Opción 1: Notebook Jupyter (Recomendado)

1. Iniciar Jupyter Notebook:
```bash
jupyter notebook
```

2. Navegar a `notebooks/shor_algorithm_rsa.ipynb`

3. Ejecutar todas las celdas: `Kernel` → `Restart & Run All`

### Opción 2: Script Python

Ejecutar el script desde la terminal:

```bash
# Factorizar 15 (por defecto)
python scripts/run_shor.py

# Factorizar otro número
python scripts/run_shor.py 21
python scripts/run_shor.py 35

# Ver ayuda
python scripts/run_shor.py --help
```

## 📁 Estructura del Proyecto

```
proyecto-shor-rsa/
│
├── notebooks/
│   └── shor_algorithm_rsa.ipynb    # Notebook principal con implementación completa
│
├── scripts/
│   └── run_shor.py                 # Script ejecutable desde terminal
│
├── results/
│   ├── summary.txt                 # Resumen ejecutivo de resultados
│   ├── conclusions.txt             # Conclusiones del experimento
│   ├── histogram_n15.png           # Distribución de mediciones N=15
│   ├── time_comparison.png         # Comparación de tiempos
│   └── scalability_analysis.png    # Análisis de escalabilidad
│
├── circuits/
│   └── shor_circuit_n15.png        # Visualización del circuito cuántico
│
├── requirements.txt                # Dependencias del proyecto
├── README.md                       # Este archivo
└── .gitignore                      # Archivos ignorados por Git
```

## 📊 Resultados Principales

### Factorización Exitosa

- **N=15**: Factores encontrados → `[3, 5]` ✓
- **N=21**: Factores encontrados → `[3, 7]` ✓
- **Tasa de éxito**: 100%

### Métricas del Circuito Cuántico

| N  | Qubits | Profundidad | Periodo (r) |
|----|--------|-------------|-------------|
| 15 | 8      | 7           | 4           |
| 21 | -      | -           | 6           |

### Comparación con Métodos Clásicos

Para números pequeños (N<100), el método clásico es más rápido debido a su simplicidad. Sin embargo, el algoritmo de Shor escala **exponencialmente mejor** para números grandes:

- **Complejidad Clásica**: O(√N) = O(2^(n/2)) operaciones (n = bits)
- **Complejidad Shor**: O((log N)³) = O(n³) operaciones

### Análisis de Escalabilidad

| N        | Bits | Clásico (ops) | Shor (ops) | Ganador  |
|----------|------|---------------|------------|----------|
| 15       | 4    | 4             | 64         | Clásico  |
| 21       | 5    | 6             | 125        | Clásico  |
| 2^50     | 50   | 33,554,432    | 125,000    | Shor     |
| 2^100    | 100  | 2^50 (enorme) | 1,000,000  | Shor     |
| RSA-2048 | 2048 | 2^1024 (∞)    | 8.6B       | Shor     |

## 💡 Conclusiones Clave

### Demostración Exitosa
✅ Se implementó correctamente el algoritmo de Shor  
✅ Factorización exitosa de N=15 y N=21  
✅ Generación de circuitos cuánticos funcionales  

### Limitaciones Actuales
⚠️ La implementación es educativa (simulación en hardware clásico)  
⚠️ Se requieren computadoras cuánticas con corrección de errores  
⚠️ RSA-2048 requeriría ~4,096 qubits lógicos (~20M qubits físicos)  

### Implicaciones de Seguridad
🔐 RSA es teóricamente vulnerable ante computación cuántica  
🔐 La criptografía post-cuántica es necesaria  
🔐 NIST ya está estandarizando algoritmos resistentes a ataques cuánticos  

## 📚 Referencias

1. Shor, P. W. (1997). "Polynomial-time algorithms for prime factorization and discrete logarithms on a quantum computer." *SIAM Journal on Computing*, 26(5), 1484-1509.

2. Nielsen, M. A., & Chuang, I. L. (2010). *Quantum Computation and Quantum Information*. Cambridge University Press.

3. Qiskit Development Team. (2024). *Qiskit Documentation*. https://qiskit.org/documentation/

4. NIST. (2024). *Post-Quantum Cryptography Standardization*. https://csrc.nist.gov/projects/post-quantum-cryptography

## 👥 Autores

- **[Tu nombre]** - Implementación práctica y desarrollo técnico
- **[Nombre de tu compañero]** - Marco teórico y documentación

**Universidad Nacional de San Antonio Abad del Cusco**  
Departamento Académico de Informática

## 📝 Licencia

Este proyecto es de código abierto y está disponible bajo la licencia MIT.

## 🐛 Solución de Problemas

### Error: "ModuleNotFoundError: No module named 'qiskit'"
```bash
pip install qiskit qiskit-aer matplotlib numpy
```

### Error: "Kernel died unexpectedly" en Jupyter
- Reduce el número de shots en el notebook (de 2048 a 512)
- Cierra otros programas para liberar memoria RAM

### Las gráficas no se muestran
```bash
pip install matplotlib
```

## ❓ FAQ (Preguntas Frecuentes)

**P: ¿Por qué el método clásico es más rápido para N=15 y N=21?**  
R: Para números pequeños (<2^20), el método clásico tiene muy pocas operaciones. La ventaja de Shor se manifiesta solo para números criptográficos grandes (>1024 bits).

**P: ¿Esto puede romper RSA real?**  
R: Teóricamente sí, pero requiere una computadora cuántica con ~4,000 qubits lógicos y corrección de errores robusta. Las computadoras cuánticas actuales (~100-1000 qubits) aún no tienen esta capacidad.

**P: ¿Cuándo será RSA vulnerable?**  
R: Se estima que en 10-20 años podríamos tener computadoras cuánticas suficientemente grandes. Por eso ya se están desarrollando algoritmos post-cuánticos.

## 📧 Contacto

Para preguntas sobre el proyecto, contactar a los autores.

---

⭐ Si este proyecto te fue útil para aprender sobre computación cuántica y el algoritmo de Shor, ¡considera darle una estrella en GitHub!

**Última actualización**: Enero 2026
