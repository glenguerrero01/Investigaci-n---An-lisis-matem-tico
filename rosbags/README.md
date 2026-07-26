# Rosbags del experimento de agarre (datos ficticios)

Seis rosbags (ROS2 Jazzy, storage SQLite3), uno por condición experimental
`{figura}_{efector}`. Cada bag contiene el topic `/grasp_result`
(`std_msgs/msg/Bool`) con 10 mensajes, uno por ensayo:
`data = True` -> agarre exitoso, `data = False` -> fallo.

| Bag                | Éxitos |
|--------------------|:------:|
| cilindro_blando    | 9/10   |
| cilindro_rigido    | 8/10   |
| esfera_blando      | 10/10  |
| esfera_rigido      | 5/10   |
| cubo_blando        | 7/10   |
| cubo_rigido        | 8/10   |

El notebook `agarre_wilson_logistica.ipynb` los importa con la librería
`rosbags` (pure-Python, no requiere instalar ROS2): `pip install rosbags`.

`generar_rosbags.py` reproduce estos bags desde cero; edita el diccionario
`EXITOS` para cambiar los datos.

También puedes inspeccionarlos con ROS2 real:
`ros2 bag info esfera_blando`
