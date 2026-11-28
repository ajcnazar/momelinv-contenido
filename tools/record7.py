"""Semana 30 nov-6 dic: serie de humor "Cosas que pasan en toda fiesta" partes 1-3 (escenas nuevas en tools/escenas/).
Uso: DPR=2 OUT_W=720 OUT_H=1280 python3 record7.py <grupo|versus|vecina>"""
import sys
import record5 as R5
from record2 import ev, cap

REPO = R5.REPO
FIN = "Síguenos: <em>parte {n}</em> 👀<br>Comenta <em>INFO</em> 💌"


def reel_grupo(page, r):
    r.mark("start")
    cap(page, "Mandas la fiesta al<br><em>grupo de la familia</em> 😬")
    ev("seal"); page.evaluate("notif('Tú', '¡Me gradúo! 🎓 Sábado 12 de dic, 7 p.m. ¡Los espero!', true)")
    r.wait(1.5)
    seq = [("Tía Marlene", "Ay qué orgullo 😍😍 ¿y dónde es?", 4),
           ("Tío Fercho", "🌻🙏 Buenos días familia, Dios los bendiga 🌻", 9),
           ("Prima Yuli", "¿Puedo llevar a mi novio? Bueno, el nuevo 🙈", 23),
           ("Abuela Carmen", "VOICE1:12", 37),
           ("Tío Fercho", "¿Qué día era?", 58),
           ("Primo Kevin", "¿Hay que llevar algo o ya?", 96),
           ("Tía Marlene", "Mija, ¿a qué hora es que es? 🤔", 148)]
    for i, (who, txt, n) in enumerate(seq):
        if txt.startswith("VOICE"):
            txt = page.evaluate("d => voice(d)", txt[5:])
        ev("tap"); page.evaluate("([w,t]) => notif(w,t)", [who, txt])
        page.evaluate("n => count(n)", n)
        if i == 2:
            cap(page, "Y empieza el <em>desfile</em><br>de preguntas 🙃")
        if i == 4:
            page.evaluate("clock('7:05')"); page.evaluate("shake()")
        r.wait(1.05)
    ev("tick"); page.evaluate("clock('7:09'); count(312); shake(); big('312 💬')")
    cap(page, "Y nadie leyó la <em>fecha</em> 🫠"); r.wait(1.7)
    page.evaluate("big(null); clear()")
    cap(page, "Lo que debí mandar<br><em>desde el principio</em> 👇"); r.wait(0.4)
    ev("seal"); page.evaluate("notif('Tú', invite(), true)"); r.wait(1.8)
    ev("tap"); page.evaluate("notif('Tía Marlene', 'Ya confirmé ✅ y me salió el mapa 😍')"); r.wait(0.9)
    ev("tap"); page.evaluate("notif('Tío Fercho', 'Faltan 11 días 🙌 ahí estaré')"); r.wait(1.3)
    cap(page, FIN.format(n=2)); r.wait(2.8)


def reel_versus(page, r):
    r.wait(0.2)
    r.mark("start")
    cap(page, "Organizar una fiesta:<br><em>expectativa vs realidad</em>")
    r.wait(1.4)
    rows = [("🕖", "Llegan a las 7:00", "", "🕘", "9:40 p.m.", "llega el primero", None),
            ("👥", "30 invitados", "", "👥", "54 invitados", "y 2 que nadie conoce", "¿?"),
            ("💸", "$2,0 millones", "presupuesto", "💸", "$2,0 millones", "presupuesto", "MONEY"),
            ("✅", "Todos confirman", "", "🦗", "Confirmaron 6", "el resto: “fijo voy”", None),
            ("🧊", "Sobra comida", "", "🧊", "10 p.m.", "no hay ni hielo", None)]
    for i, (e1, b1, t1, e2, b2, t2, s) in enumerate(rows):
        ev("tap"); page.evaluate("([e,b,t]) => ex(e,b,t)", [e1, b1, t1]); r.wait(0.55)
        ev("tick")
        if s == "MONEY":
            page.evaluate("([e,b,t]) => { window.__m = re(e,b,t,'😰'); }", [e2, b2, t2])
            page.evaluate("money(window.__m, 2.0, 3.8, 1100)")
            cap(page, "El presupuesto que<br><em>se dispara</em> 📈"); r.wait(1.6)
        else:
            page.evaluate("([e,b,t,s]) => re(e,b,t,s)", [e2, b2, t2, s]); r.wait(1.15)
    cap(page, "Lo que <em>sí</em> puedes<br>controlar 👇"); r.wait(0.3)
    ev("seal"); page.evaluate("fix(true)"); r.wait(2.9)
    cap(page, FIN.format(n=3)); r.wait(2.8)


def reel_vecina(page, r):
    r.wait(0.2)
    r.mark("start")
    cap(page, "Cuando la vecina se<br><em>entera de tu fiesta</em> 👀")
    for _ in range(3):
        ev("tick"); r.wait(0.5)
    x, y = R5.center(page, "#yes"); R5.tap(page, x, y, "seal"); page.evaluate("answer()"); r.wait(0.5)
    lines = ["Mija, ¿y esas 4 cajas de cerveza que subieron? 🍺",
             "Vi al señor del sonido midiendo la terraza 👀",
             "¿La fiesta es el sábado? Porque yo el sábado estoy libre 💅",
             "¿Y es con comida o ya uno va comido?"]
    for i, t in enumerate(lines):
        ev("tap"); page.evaluate("t => say(t)", t)
        if i == 1:
            cap(page, "Sabe <em>más que tú</em><br>de tu fiesta 😂")
        r.wait(1.45)
    page.evaluate("jump(1847)"); ev("tick"); page.evaluate("big('30:47 ⏱️')")
    cap(page, "Media hora <em>después</em>…"); r.wait(1.5); page.evaluate("big(null)")
    cap(page, "Mejor <em>invítala bien</em> 💌<br>(con sus cupos)"); r.wait(0.3)
    ev("seal"); page.evaluate("say('Te la mando ya, doña Edilma 💌' + invite(), 'TÚ')"); r.wait(1.9)
    ev("tap"); page.evaluate("say('Ay qué belleza 😍 confirmé mi cupo… ¿y el de mi hermana? 🙈')"); r.wait(1.8)
    cap(page, FIN.format(n=4)); r.wait(2.8)


R5.REELS.update({
    "grupo": (f"{REPO}/tools/escenas/notificaciones/index.html", reel_grupo),
    "versus": (f"{REPO}/tools/escenas/expectativa-realidad/index.html", reel_versus),
    "vecina": (f"{REPO}/tools/escenas/llamada-vecina/index.html", reel_vecina),
})
R5.STYLE.update({
    "grupo": ("rgba(45,42,85,.9)", "#FFD39A"),
    "versus": ("rgba(30,27,36,.92)", "#FFD23F"),
    "vecina": ("rgba(10,26,36,.88)", "#7EE0B0"),
})

if __name__ == "__main__":
    R5.main(sys.argv[1])
