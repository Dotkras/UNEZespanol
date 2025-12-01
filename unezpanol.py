# Intérprete UNEZPAÑOL con type hints
from __future__ import annotations
import re
from typing import Any, Dict, List

variables: Dict[str, Any] = {}

def evaluar(expr: str) -> Any:
    for nombre, valor in variables.items():
        expr = re.sub(rf'\b{nombre}\b', repr(valor), expr)
    return eval(expr)

def interpretar(codigo: List[str]) -> None:
    i = 0
    while i < len(codigo):
        linea = codigo[i].strip()
        if linea == "" or linea.startswith("#"):
            i += 1
            continue
        m = re.match(r'(entero|cadena)\s+(\w+)\s*=\s*(.+);', linea)
        if m:
            tipo, nombre, valor = m.groups()
            valor = valor.strip().strip('"')
            variables[nombre] = int(valor) if tipo == "entero" else valor
            i += 1
            continue
        m = re.match(r'Imprimir\((.+)\);', linea)
        if m:
            print(evaluar(m.group(1)))
            i += 1
            continue
        m = re.match(r'Pausar\(\);', linea)
        if m:
            input("Pausa...")
            i += 1
            continue
        if linea.startswith("Si") and "Entonces" in linea:
            condicion = re.findall(r'Si\s+(.+)\s+Entonces', linea)[0]
            bloque = []
            i += 1
            nivel = 1
            while i < len(codigo) and nivel > 0:
                l = codigo[i].strip()
                if l.startswith("Si") and "Entonces" in l:
                    nivel += 1
                elif l == "FinSi":
                    nivel -= 1
                    if nivel == 0:
                        i += 1
                        break
                if nivel > 0:
                    bloque.append(codigo[i])
                i += 1
            if evaluar(condicion):
                interpretar(bloque)
            continue
        raise SyntaxError(f"Línea no reconocida: {linea}")
