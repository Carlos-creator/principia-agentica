"""Evalúa un clasificador binario. Solo usa la biblioteca estándar.

Uso:
    python herramientas/evaluar.py test.csv --validacion val.csv --costo-fp 1 --costo-fn 5

Los CSV llevan las columnas "y" (0 o 1) y "p" (probabilidad de la clase 1).
El umbral se elige en validación, nunca en test. Sin validación se usa el
umbral teórico costo_fp / (costo_fp + costo_fn), que supone calibración.
"""

import argparse
import csv
import json
import math
import random

MINIMO_POR_CLASE = 10


def leer_csv(ruta):
    with open(ruta, newline="", encoding="utf-8-sig") as archivo:
        filas = list(csv.DictReader(archivo))
    if not filas or not {"y", "p"} <= set(filas[0]):
        raise ValueError(f"{ruta}: se esperan filas con las columnas y, p")
    y, p = [], []
    for numero, fila in enumerate(filas, 1):
        try:
            y.append(float(fila["y"]))
            p.append(float(fila["p"]))
        except (TypeError, ValueError):
            raise ValueError(f"{ruta}: el caso {numero} tiene un valor vacío o no numérico")
    validar(y, p)
    return [int(v) for v in y], p


def validar(y, p):
    if len(y) != len(p):
        raise ValueError("y y p deben tener el mismo largo")
    if set(y) != {0, 1}:
        raise ValueError("y debe contener ambas clases, 0 y 1")
    if not all(0 <= v <= 1 for v in p):
        raise ValueError("p debe estar entre 0 y 1")


def dividir(a, b):
    return a / b if b else 0.0


def grupos(y, p):
    """Entrega (puntaje, positivos, negativos) de mayor a menor puntaje."""
    conteo = {}
    for real, prob in zip(y, p):
        conteo.setdefault(prob, [0, 0])[0 if real else 1] += 1
    return [(s, *conteo[s]) for s in sorted(conteo, reverse=True)]


def auc_roc(y, p):
    vp = area = 0
    for _, pos, neg in grupos(y, p):
        area += neg * (vp + pos / 2)
        vp += pos
    return area / (sum(y) * (len(y) - sum(y)))


def auc_pr(y, p):
    """Precisión promedio (average precision)."""
    vp = vistos = total = 0
    for _, pos, neg in grupos(y, p):
        vp += pos
        vistos += pos + neg
        total += pos * vp / vistos
    return total / sum(y)


def log_loss(y, p, eps=1e-15):
    limpio = [min(max(v, eps), 1 - eps) for v in p]
    return -sum(math.log(v if r else 1 - v) for r, v in zip(y, limpio)) / len(y)


def brier(y, p):
    return sum((v - r) ** 2 for r, v in zip(y, p)) / len(y)


def ece(y, p, rangos=10):
    cajas = [[0, 0.0, 0] for _ in range(rangos)]
    for real, prob in zip(y, p):
        caja = cajas[min(int(prob * rangos), rangos - 1)]
        caja[0] += 1
        caja[1] += prob
        caja[2] += real
    return sum(abs(suma - pos) for n, suma, pos in cajas if n) / len(y)


def elegir_umbral(y, p, costo_fp, costo_fn):
    """Umbral de menor costo; se predice positivo si p >= umbral."""
    fp, fn = 0, sum(y)
    mejor = (fn * costo_fn, math.inf)
    for puntaje, pos, neg in grupos(y, p):
        fp += neg
        fn -= pos
        costo = fp * costo_fp + fn * costo_fn
        if costo < mejor[0]:
            mejor = (costo, puntaje)
    return mejor[1]


def decision(y, p, umbral, costo_fp, costo_fn):
    vp = sum(1 for r, v in zip(y, p) if r and v >= umbral)
    fp = sum(1 for r, v in zip(y, p) if not r and v >= umbral)
    fn = sum(y) - vp
    vn = len(y) - vp - fp - fn
    precision, recall = dividir(vp, vp + fp), dividir(vp, vp + fn)
    raiz = math.sqrt((vp + fp) * (vp + fn) * (vn + fp) * (vn + fn))
    return {
        "vp": vp, "fp": fp, "fn": fn, "vn": vn,
        "precision": precision,
        "recall": recall,
        "f1": dividir(2 * vp, 2 * vp + fp + fn),
        "mcc": dividir(vp * vn - fp * fn, raiz),
        "accuracy": (vp + vn) / len(y),
        "costo_por_caso": (fp * costo_fp + fn * costo_fn) / len(y),
    }


def intervalo(metrica, y, p, repeticiones=500, semilla=0):
    """Intervalo de 95% por bootstrap; None si hay muy pocos casos de una clase."""
    if min(sum(y), len(y) - sum(y)) < MINIMO_POR_CLASE:
        return None
    azar, valores = random.Random(semilla), []
    for _ in range(repeticiones):
        idx = azar.choices(range(len(y)), k=len(y))
        muestra = [y[i] for i in idx]
        if 0 < sum(muestra) < len(muestra):
            valores.append(metrica(muestra, [p[i] for i in idx]))
    if not valores:
        return None
    valores.sort()
    ultimo = len(valores) - 1
    return [valores[round(0.025 * ultimo)], valores[round(0.975 * ultimo)]]


def evaluar(y, p, validacion=None, costo_fp=1.0, costo_fn=1.0, repeticiones=500):
    validar(y, p)
    if not all(math.isfinite(c) and c > 0 for c in (costo_fp, costo_fn)):
        raise ValueError("los costos deben ser números mayores que 0")
    if validacion:
        validar(*validacion)
        umbral = elegir_umbral(*validacion, costo_fp, costo_fn)
        origen = "validación"
    else:
        umbral, origen = costo_fp / (costo_fp + costo_fn), "teórico"
    tasa = sum(y) / len(y)
    brier_base = tasa * (1 - tasa)
    avisos = []
    if min(sum(y), len(y) - sum(y)) < MINIMO_POR_CLASE:
        avisos.append(f"Menos de {MINIMO_POR_CLASE} casos de una clase: sin intervalos; "
                      "no saques conclusiones firmes de estas métricas.")
    return {
        "avisos": avisos,
        "casos": len(y),
        "prevalencia": tasa,
        "probabilidades": {
            "log_loss": log_loss(y, p),
            "brier": brier(y, p),
            "brier_skill_score": 1 - brier(y, p) / brier_base,
            "ece": ece(y, p),
        },
        "orden": {
            "auc_pr": auc_pr(y, p),
            "auc_pr_ic95": intervalo(auc_pr, y, p, repeticiones),
            "auc_roc": auc_roc(y, p),
            "auc_roc_ic95": intervalo(auc_roc, y, p, repeticiones),
        },
        "umbral": {"valor": umbral if math.isfinite(umbral) else None, "origen": origen},
        "decision": decision(y, p, umbral, costo_fp, costo_fn),
        "linea_base": {
            "auc_pr": tasa,
            "auc_roc": 0.5,
            "brier": brier_base,
            "accuracy": max(tasa, 1 - tasa),
            "costo_por_caso": min((1 - tasa) * costo_fp, tasa * costo_fn),
        },
    }


def main():
    parser = argparse.ArgumentParser(description="Evalúa un clasificador binario.")
    parser.add_argument("test")
    parser.add_argument("--validacion")
    parser.add_argument("--costo-fp", type=float, default=1.0)
    parser.add_argument("--costo-fn", type=float, default=1.0)
    parser.add_argument("--bootstrap", type=int, default=500)
    args = parser.parse_args()
    try:
        validacion = leer_csv(args.validacion) if args.validacion else None
        informe = evaluar(*leer_csv(args.test), validacion,
                          args.costo_fp, args.costo_fn, args.bootstrap)
    except (OSError, ValueError) as error:
        parser.error(str(error))
    print(json.dumps(informe, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
