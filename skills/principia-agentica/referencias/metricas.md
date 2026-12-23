# Elegir métricas

La métrica correcta es la que empeora cuando ocurre el error que más te cuesta.

## Decidir en orden

1. **¿Qué predices?** Si es un número, usa MAE, RMSE o MASE. Si es una clase, sigue.
2. **¿Qué usarás del modelo?**
   - La probabilidad: Log-Loss o Brier, más una curva de calibración.
   - El orden: AUC-PR si los positivos son raros, AUC-ROC si no. Si solo revisas K casos, Precision@K.
   - La decisión final: sigue.
3. **¿Qué error duele más?**
   - Falsa alarma: Precision.
   - Omisión: Recall.
   - Ambos, importa la clase positiva: F1.
   - Ambos, importan las dos clases: MCC.

No optimices Precision o Recall por sí solas: fija un mínimo para una y maximiza la otra.

## Errores frecuentes

- **MCC** depende de la prevalencia. Es más robusto que accuracy, no inmune al desbalance.
- **AUC-ROC** no depende de la prevalencia, pero puede ocultar una precisión baja.
- **AUC-PR** tiene como línea base la proporción de positivos. No la compares entre datasets con prevalencias distintas.
- **Brier** parece excelente con eventos raros: con 1% de positivos, predecir siempre 0.01 da 0.0099. Usa el Brier Skill Score.
- **ECE** puede ser casi perfecto en un modelo inútil que siempre predice la prevalencia, y cambia según los rangos.
- **Accuracy** supone que ambos errores cuestan lo mismo. Compárala con predecir siempre la clase mayoritaria.
- **Umbral:** elígelo en validación según los costos, no uses 0.5 por defecto.

## Datos

- Divide los datos antes de ajustar cualquier transformación. En series, divide por tiempo; con datos agrupados, por grupo.
- Usa test solo al final e informa la incertidumbre, sobre todo con pocos datos.
- En series, compara con un pronóstico ingenuo (MASE).

## Agentes

| Nivel | Medir |
|---|---|
| Resultado | Éxito según el estado final y consistencia entre repeticiones |
| Trayectoria | Herramienta y argumentos correctos, llamadas fallidas, pasos de más |
| Operación | Costo por tarea exitosa, latencia p95, derivaciones, acciones indebidas |

Con 90% de éxito por intento, acertar 5 seguidas ocurre cerca del 59% de las veces, si los intentos son independientes.

Empieza con 20 a 50 casos, incluidos fallos conocidos, y repítelos con cada cambio de prompt, modelo o herramienta. Un LLM como juez también es un clasificador: compáralo antes con etiquetas humanas.
