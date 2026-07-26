
# Análisis estadístico del agarre: pinza blanda vs. rígida (UR3)
Repositorio de códigos de python utilizados para el cálculo matemático en análisis de resultados del agarre de una pinza de robótica blanda frente a una pinza rígida
Presnetado por Glen Alejandro Guerrero

Análisis de la **tasa de éxito de agarre** de una pinza bioinspirada (robótica blanda) frente a un efector rígido sobre tres geometrías (cilindro, esfera, cubo), a partir de registros **rosbag2** de ROS2. Forma parte del TFM *«Robótica Blanda aplicada al Cobot UR3»*.

Cada ensayo es un experimento de Bernoulli (éxito/fallo), por lo que el análisis usa las herramientas correctas para datos binarios: **intervalo de confianza de Wilson** y **regresión logística** con interacción efector × geometría.

## Estructura

```
.
├── agarre_wilson_logistica.ipynb   # Notebook con todo el análisis
└── rosbags/                        # Datos: un bag por condición
    ├── cilindro_blando/  ├── esfera_blando/  ├── cubo_blando/
    ├── cilindro_rigido/  ├── esfera_rigido/  └── cubo_rigido/
```

Cada bag es un rosbag2 (SQLite3, ROS2 Jazzy) con el topic `/grasp_result` (`std_msgs/msg/Bool`) y 10 mensajes, uno por ensayo: `True` = agarre exitoso, `False` = fallo.

## Requisitos

```bash
pip install rosbags numpy pandas scipy statsmodels matplotlib
```

`rosbags` es pure-Python, por lo que **no hace falta instalar ROS2** para ejecutar el análisis.

## Uso

Abre el notebook y ejecuta todas las celdas (*Run All*):

```bash
jupyter notebook agarre_wilson_logistica.ipynb
```

Para usar tus propios datos, sustituye la carpeta `rosbags/` por tus grabaciones respetando el patrón de nombres `{figura}_{efector}` y el topic `/grasp_result`. No hay que tocar el código.

## Qué hace el código

1. **Importación** — recorre `rosbags/`, deserializa los mensajes de cada bag y reconstruye la tabla de ensayos; verifica que cada condición tenga 10 ensayos (control de datos faltantes).
2. **Intervalo de Wilson** — calcula la tasa de éxito por celda con su IC 95 %, implementado desde la fórmula y verificado contra `statsmodels`.
3. **Regresión logística** — ajusta el modelo con interacción efector × geometría, diagnostica la *separación perfecta* (celda con 10/10 éxitos) y la resuelve con la corrección de **Firth**.

## Resultados

Tasa de éxito (k/10) e IC 95 % de Wilson:

| Figura   | Blando            | Rígido            |
|----------|-------------------|-------------------|
| Cilindro | 0.90 [0.60, 0.98] | 0.80 [0.49, 0.94] |
| Esfera   | 1.00 [0.72, 1.00] | 0.50 [0.24, 0.76] |
| Cubo     | 0.70 [0.40, 0.89] | 0.80 [0.49, 0.94] |

- Los intervalos de blando y rígido **solo dejan de solaparse en la esfera** → única diferencia con respaldo estadístico, a favor del efector blando.
- La regresión logística coincide: la interacción efector × cubo es **negativa** (ventaja del blando anulada en el cubo) y la interacción efector × esfera es **positiva** (estimable de forma estable solo con Firth, por la separación perfecta del 10/10).

**Conclusión:** la ventaja de la pinza blanda es **máxima en la esfera y nula o desfavorable en el cubo**, confirmando la hipótesis. La separación perfecta advierte que *n* = 10 por celda es escaso para la inferencia logística; conviene ampliar las repeticiones o reportar el modelo con corrección de Firth.

> Los datos incluidos son **ficticios**, para demostrar el flujo de análisis.
