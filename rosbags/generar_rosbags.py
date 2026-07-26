"""
Genera 6 rosbags (ROS2 Jazzy, storage SQLite3) con los resultados ficticios
del experimento de agarre: un bag por condicion (figura x efector).
Cada bag contiene el topic /grasp_result (std_msgs/msg/Bool) con 10 mensajes,
uno por ensayo:  data=True  -> agarre exitoso ; data=False -> fallo.
"""
from pathlib import Path
import shutil
from rosbags.rosbag2 import Writer
from rosbags.typesys import Stores, get_typestore

# --- Resultados ficticios: numero de exitos (k) de n=10 por condicion ---
EXITOS = {
    ("cilindro", "blando"): 9, ("cilindro", "rigido"): 8,
    ("esfera",   "blando"): 10, ("esfera",   "rigido"): 5,
    ("cubo",     "blando"): 7, ("cubo",     "rigido"): 8,
}
N = 10
TOPIC = "/grasp_result"
MSGTYPE = "std_msgs/msg/Bool"

ts = get_typestore(Stores.ROS2_JAZZY)
Bool = ts.types[MSGTYPE]

root = Path("rosbags")
if root.exists():
    shutil.rmtree(root)
root.mkdir()

t0 = 1_700_000_000_000_000_000  # timestamp base en nanosegundos
for (figura, efector), k in EXITOS.items():
    # patron de exitos: k unos seguidos de (N-k) ceros (el orden no afecta la tasa)
    resultados = [1] * k + [0] * (N - k)
    bag_dir = root / f"{figura}_{efector}"
    with Writer(bag_dir, version=8) as w:
        conn = w.add_connection(TOPIC, MSGTYPE, typestore=ts)
        for i, e in enumerate(resultados):
            msg = Bool(data=bool(e))
            raw = ts.serialize_cdr(msg, MSGTYPE)
            w.write(conn, t0 + i * 1_000_000_000, raw)  # 1 ensayo por segundo
    print(f"  {bag_dir.name:20s}  {k}/{N} exitos  ->  {bag_dir}")

print("\n6 rosbags generados en:", root.resolve())
