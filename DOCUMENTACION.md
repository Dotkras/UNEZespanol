# Documentación Técnica – Intérprete UNEZPAÑOL

## 1. Descripción General

UNEZPAÑOL es un intérprete de un lenguaje de programación en español desarrollado en **Python**.  
Permite ejecutar código escrito con sintaxis en español, soportando:

- Declaración de variables
- Impresión de valores
- Pausa de ejecución
- Estructuras condicionales
- Evaluación de expresiones

El objetivo principal del proyecto es **educativo**, para comprender cómo funciona un intérprete básico.

---

## 2. Requisitos del Sistema

- Python **3.8 o superior**
- Sistema operativo: Windows, Linux o macOS

Herramientas adicionales para desarrollo:
- pytest
- pytest-cov
- pylint
- mypy
- coverage

---

## 3. Estructura del Proyecto

/unezpanol
├── unezpanol.py
├── test_unezpanol.py
├── requirements.txt
├── .github/
│ └── workflows/
│ └── ci.yml
├── README.md
└── DOCUMENTACION.md