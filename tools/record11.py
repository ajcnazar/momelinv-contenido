"""Semana 28 dic 2026 - 3 ene 2027: serie de humor partes 13-15 (escenas nuevas) + reels de las invitaciones
nuevas polaroid-aniversario y cajita-bautizo (quedan en reels/pendientes/ para la semana siguiente).
Uso: DPR=2 OUT_W=720 OUT_H=1280 [FAKE_NOW=...] python3 record11.py <buscador|agueros|enero|polaroid|cajita>"""
import os, sys
import record5 as R5
import record as R
from record2 import ev, cap, tap, center, ripple

REPO = R5.REPO
FIN = '<span style="font-size:18.5px">Síguenos para la <em>parte {n}</em> 👀</span><br>Comenta <em>INFO</em> 💌'
FIN_INV = '<span style="font-size:18.5px">Síguenos: <em>1 diseño al día</em> 💛</span><br>Comenta <em>INFO</em> 💌'

if os.environ.get("FAKE_NOW"):
    R.INIT = """(() => { const off = new Date('%s').getTime() - Date.now(); const _D = Date;
  class FD extends _D { constructor(...a) { if (a.length === 0) super(_D.now() + off); else super(...a); } static now() { return _D.now() + off; } }
  window.Date = FD; })();""" % os.environ["FAKE_NOW"] + R.INIT


def reel_buscador(page, r):
    r.wait(0.2)
    r.mark("start")
    cap(page, "Lo que busca tu primo<br>antes de <em>tu fiesta</em> 🔍")
    r.wait(0.5)
    steps = [
        ("casual elegante significa", "casual elegante ", ["con chancletas se puede?", "es jean y crocs?"],
         ("2:14 p.m.", "casual elegante con chancletas se puede? 🩴", None, 0), "Primero, el <em>código</em><br>de vestimenta 👗"),
        ("si dice 8 pm a qué hora", "si dice 8 pm ", ["sirven la comida", "llego en barranquilla"],
         ("5:30 p.m.", "si dice 8 p.m. ¿a qué hora sirven la comida? 🍗", None, 0), None),
        ("cuánto se regala en", "cuánto se regala en ", ["un cumpleaños de 30", "2027 sin quedar mal"],
         ("6:02 p.m.", "cuánto se regala en un cumple de 30 sin quedar mal 💸", None, 0), "Después, el <em>regalo</em>… 💸"),
        ("se puede llevar tupper", "se puede llevar tupper ", ["a una fiesta", "sin que se note"],
         ("7:15 p.m.", "se puede llevar tupper a una fiesta 🥡", "cómo hacerlo sin que se note", 0), "Lo más <em>importante</em> 🥡😂"),
        ("dónde queda salón los", "dónde queda salón los ", ["almendros", "almendros ¿soledad o malambo?"],
         ("9:47 p.m.", "dónde queda Salón Los Almendros 😰", "ya voy tarde", 1), "Y a las <em>9:47 p.m.</em>… 😰"),
    ]
    for q, base, sg, h, c in steps:
        ev("tap"); page.evaluate("q => { type(q, 650); }", q); r.wait(0.75)
        page.evaluate("([b,l]) => sug(b,l)", [base, sg]); r.wait(0.75)
        ev("tick"); page.evaluate("([a,b,c,d]) => push(a,b,c,d)", list(h))
        if c:
            cap(page, c)
        r.wait(0.75)
    ev("seal"); page.evaluate("big('La invitación<br>era un audio<br>de 3 minutos 😂')"); r.wait(1.9); page.evaluate("big(null)")
    cap(page, "La invitación que<br><em>responde todo</em> 👇"); r.wait(0.3)
    ev("seal"); page.evaluate("sol()"); r.wait(2.7)
    cap(page, FIN.format(n=14)); r.wait(2.8)


def reel_agueros(page, r):
    for a in [("maleta", "🧳", "Vuelta a la cuadra con la maleta"), ("amar", "💛", "Ropa interior amarilla"),
              ("lent", "🫘", "Lentejas en el bolsillo"), ("viejo", "🔥", "Quemar el año viejo"),
              ("bill", "💵", "Billete en el zapato"), ("uvas", "🍇", "12 uvas con las campanadas")]:
        page.evaluate("a => add(...a)", list(a))
    page.evaluate("clock(300)")
    r.wait(0.2)
    r.mark("start")
    cap(page, "Esta noche a las<br><em>11:55</em> en tu casa 🎆")
    r.wait(1.0)
    steps = [("maleta", 1, "la abuela salió… y no ha vuelto 🏃🏻‍♀️", 262), ("amar", 0, "agotada en el centro desde el 28 😩", 214),
             ("lent", 0, "el tío Rafa se las comió 🫠", 168), ("viejo", 1, "tenía la camisa del tío Rafa 😳", 118),
             ("bill", 1, "era el de las empanadas 🥟", 64), ("uvas", 0, "me comí 4… y ya es 2027 🍇", 0)]
    for i, (k, ok, note, s) in enumerate(steps):
        ev("tick" if ok else "tap"); page.evaluate("([k,o,n,s]) => { mark(k,!!o,n); clock(s); }", [k, ok, note, s])
        if i == 1:
            cap(page, "Los <em>agüeros</em><br>contra el reloj ⏰")
        if i == 5:
            cap(page, "Y las <em>uvas</em>… 🍇")
        r.wait(0.95 if i < 5 else 0.8)
    ev("seal"); page.evaluate("newyear()"); r.wait(1.1)
    page.evaluate("big('¡Feliz 2027! 🎆<br>Y la tía: “¿y la<br>próxima fiesta<br>dónde es?” 😂')"); r.wait(2.0); page.evaluate("big(null)")
    cap(page, "Propósito <em>2027</em> 👇"); r.wait(0.3)
    ev("seal"); page.evaluate("sol()"); r.wait(2.7)
    cap(page, FIN.format(n=15)); r.wait(2.8)


def reel_enero(page, r):
    page.evaluate("money(600000)")
    r.wait(0.2)
    r.mark("start")
    cap(page, "Enero en una familia<br><em>costeña</em> 📅😂")
    r.wait(0.9)
    seq = [(1, "🍲", "sancocho", 560000, None, None), (3, "🎂", "cumple Yuli", 480000, ("Tía Nora", "¿La vaca pa’l ponqué de Yuli? 🐄 20 mil c/u"), None),
           (6, "👑", "Reyes", 430000, None, "Y siguen<br><em>llegando</em>… 😳"), (9, "👶🏽", "bautizo", 330000, None, None),
           (10, "🎓", "grado Kevin", 250000, ("Kevin", "¡Por fin me gradué! 🎓 Fiesta en la casa 🔊"), None),
           (16, "🎉", "50 tía Nora", 140000, None, None), (23, "👰🏻", "despedida", 60000, ("Prima Yesi", "Despedida de soltera: cuota 80 mil 💅"), "Y la <em>billetera</em>… 👛"),
           (30, "🏴‍☠️", "cumple Tomás", 12500, None, None)]
    for d, e, t, m, msg, c in seq:
        ev("tap"); page.evaluate("([d,e,t,m]) => { ev(d,e,t); money(m); }", [d, e, t, m])
        if msg:
            ev("tick"); page.evaluate("([a,b]) => msg(a,b)", list(msg))
        if c:
            cap(page, c)
        r.wait(0.85)
    ev("seal"); page.evaluate("big('8 fiestas…<br>y 1 quincena 😂')"); r.wait(1.8); page.evaluate("big(null)")
    cap(page, "Si la fiesta es <em>tuya</em> 👇"); r.wait(0.3)
    ev("seal"); page.evaluate("sol()"); r.wait(2.7)
    cap(page, FIN.format(n=16)); r.wait(2.8)


R5.REELS.update({
    "buscador": (f"{REPO}/tools/escenas/buscador-invitado/index.html", reel_buscador),
    "agueros": (f"{REPO}/tools/escenas/agueros-31/index.html", reel_agueros),
    "enero": (f"{REPO}/tools/escenas/enero-calendario/index.html", reel_enero),
})
R5.STYLE.update({
    "buscador": ("rgba(36,48,92,.94)", "#FFD45E"),
    "agueros": ("rgba(43,33,64,.94)", "#FFCF4D"),
    "enero": ("rgba(120,36,24,.94)", "#FFD27A"),
})

def reel_polaroid(page, r):
    r.wait(0.2)
    r.mark("start")
    cap(page, "POV: tus papás cumplen<br><em>25 años</em> 📸")
    r.wait(1.0)
    x, y = center(page, "#shutter"); tap(page, x, y, "seal"); r.wait(1.3)
    cap(page, "La invitación es una<br><em>foto instantánea</em>")
    for _ in range(7):
        ev("tap"); page.evaluate("shake()"); r.wait(0.3)
    r.wait(1.6)
    cap(page, "Y un cordel con<br>la <em>historia</em> 🤍"); r.wait(1.0)
    for i, c in ((1, "Los días que faltan<br>son <em>exposiciones</em> 📷"), (2, "Y una foto de<br><em>cómo llegar</em> 📍")):
        ev("tap"); page.evaluate(f"go({i})"); cap(page, c); r.wait(1.7)
    ev("tap"); page.evaluate("go(4)"); r.wait(0.7)
    x, y = center(page, ".hang[data-i='4']"); ripple(page, x, y); page.evaluate("openRsvp()"); r.wait(0.6)
    cap(page, "Confirman dejando<br><em>su foto</em> en el mural")
    for k in range(1, 9):
        page.evaluate("t => typeName(t)", "Tía Nora"[:k]); r.wait(0.07)
    ev("tick"); page.evaluate("pick(2)"); r.wait(0.6)
    ev("seal"); page.evaluate("pin()"); r.wait(2.0)
    cap(page, FIN_INV); r.wait(2.8)


def reel_cajita(page, r):
    r.wait(0.2)
    r.mark("start")
    cap(page, "Dale cuerda a la<br><em>invitación</em> 🎶")
    r.wait(0.8)
    for _ in range(4):
        x, y = center(page, "#key"); tap(page, x, y, "tick"); r.wait(0.42)
    ev("seal"); r.wait(1.4)
    cap(page, "Se abre como una<br><em>cajita musical</em> 🕊️"); r.wait(1.6)
    for k, c in (("dia", "Cada cajón guarda<br>un <em>detalle</em>"), ("musica", "La cuenta regresiva<br>es una <em>partitura</em> 🎼")):
        x, y = center(page, f".dr[data-k='{k}']"); tap(page, x, y, "tap"); cap(page, c); r.wait(1.8)
    x, y = center(page, ".dr[data-k='padrinos']"); tap(page, x, y, "tap"); r.wait(1.3)
    ev("tap"); page.evaluate("showCard('rsvp')"); r.wait(0.7)
    cap(page, "Y confirman<br><em>atando el lazo</em> 🎀")
    ev("tap"); page.evaluate("setG(1)"); r.wait(0.5)
    ev("seal"); page.evaluate("tie()"); r.wait(2.2)
    cap(page, FIN_INV); r.wait(2.8)


R5.REELS.update({
    "polaroid": (f"{REPO}/invitaciones/polaroid-aniversario/index.html", reel_polaroid),
    "cajita": (f"{REPO}/invitaciones/cajita-bautizo/index.html", reel_cajita),
})
R5.STYLE.update({
    "polaroid": ("rgba(42,38,34,.94)", "#E6E9EC"),
    "cajita": ("rgba(107,68,40,.94)", "#ECD496"),
})


if __name__ == "__main__":
    R5.main(sys.argv[1])
