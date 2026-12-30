"""Reels tipo JUEGO / RETO (formato de 3 carriles que bajan al ritmo, como los retos de seguir el ritmo).
Se juega SIN LOS DEDOS (el celular está en la mano): cabeza, ojos, pies, boca, cejas…
Uso: DPR=2 OUT_W=720 OUT_H=1280 BPM=108 python3 record12.py entrega
La partitura se arma aquí en Python a partir del BPM de la pista (tools/musica.py) para que cada sobre
llegue justo en un golpe de la música, y los efectos de sonido se registran en los mismos tiempos."""
import os, sys, time, random
import record5 as R5
import record2 as R2

REPO = R5.REPO
BPM = float(os.environ.get("BPM", "108"))
B = 60.0 / BPM


def partitura_entrega():
    rnd = random.Random(1231)
    notes, last = [], 1
    def lane():
        nonlocal last
        l = rnd.choice([x for x in range(3) if x != last] if rnd.random() < .75 else [0, 1, 2]); last = l; return l
    for b in range(8, 24, 2):                       # nivel 1: cada 2 golpes (8 sobres)
        notes.append(dict(t=b * B, lane=lane(), kind="inv"))
    for b in range(26, 40):                         # nivel 2: lluvia de sobres, cada golpe (14)
        notes.append(dict(t=b * B, lane=lane(), kind="gold"))
    bad = {45.0, 47.5, 50.0, 52.0}
    b = 43.0
    while b <= 52.5:                                # nivel 3: cada medio golpe, con 4 audios de la tía
        notes.append(dict(t=b * B, lane=lane(), kind="bad" if b in bad else "inv"))
        b += 0.5
    levels = [
        dict(t=6 * B, big="NIVEL 1", tag="DESPACIO", title="NIVEL 1 · DESPACIO", sub="Mueve la cabeza cuando el sobre llegue al buzón 🙆", travel=2.0, speed=1),
        dict(t=24 * B, big="NIVEL 2", tag="¡LLUVIA DE SOBRES! 💸", title="NIVEL 2 · LLUVIA DE SOBRES", sub="¡Que no se te escape ninguno!", travel=1.45, speed=1.6),
        dict(t=41 * B, big="NIVEL 3", tag="¡A TODA!", title="NIVEL 3 · ¡A TODA!", sub="Si sale el audio de la tía 🎤 ¡quieto!", travel=1.1, speed=2.3),
    ]
    count = [dict(t=0.0, txt="3", sub="Sin manos: solo la cabeza 🙆", ms=B * 2000 - 80), dict(t=2 * B, txt="2", ms=B * 2000 - 80),
             dict(t=4 * B, txt="1", ms=B * 2000 - 80)]
    end = 54 * B
    return dict(notes=notes, levels=levels, count=count, end=end), end + 4.6


def reel_entrega(page, r):
    cfg, total = partitura_entrega()
    r.wait(0.25)
    r.mark("start")
    page.evaluate("cfg => startGame(cfg)", cfg)
    T0 = time.time()
    for c in cfg["count"]:
        R2.EVENTS.append(("tick", T0 + c["t"]))
    for L in cfg["levels"]:
        R2.EVENTS.append(("seal", T0 + L["t"]))
    for n in cfg["notes"]:
        R2.EVENTS.append(("tick" if n["kind"] == "bad" else "tap", T0 + n["t"]))
    R2.EVENTS.append(("seal", T0 + cfg["end"]))
    R2.EVENTS.append(("cap", T0 + cfg["end"] + 0.7))
    r.wait(total)


R5.REELS.update({"entrega": (f"{REPO}/tools/escenas/reto-entrega/index.html", reel_entrega)})
R5.STYLE.update({"entrega": ("rgba(29,20,80,.94)", "#FFD84D")})

if __name__ == "__main__":
    R5.main(sys.argv[1])
