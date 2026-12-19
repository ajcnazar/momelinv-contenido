"""Semana 21-27 dic 2026: serie de humor partes 10-12 (escenas nuevas) + reels de nochebuena-recetario y calendario-boda-2027
(y luego tarot-30 y mapa-tesoro, invitaciones nuevas cuyo reel sale la semana siguiente).
Uso: DPR=2 OUT_W=720 OUT_H=1280 [FAKE_NOW=2026-12-21T19:00:00-05:00] python3 record10.py <hoja|galeria|votacion|nochebuena|calendario|tarot|tesoro>
FAKE_NOW adelanta el reloj de la página para que la cuenta regresiva muestre lo que verá el invitado el día de la publicación."""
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


def reel_hoja(page, r):
    r.wait(0.2)
    r.mark("start")
    cap(page, "La lista de <em>quién lleva<br>qué</em> para el 24 🎄")
    r.wait(0.5)
    seq = [(0, "Gaseosa 🥤", "g", None), (1, "Gaseosa", "g", "Y empieza<br>la <em>repetidera</em> 🥤"), (2, "Hielo 🧊", "h", None),
           (3, "Yo pongo la casa 🏠", None, None), (4, "Gaseosa (la grande)", "g", None), (5, "gaseosa jaja", "g", "Nadie <em>lee</em><br>lo de arriba 😂"),
           (6, "Hielo", "h", None), (7, "Fijo llevo algo 👍", None, None), (8, "Gaseosa 🥤🥤", "g", None)]
    for i, t, k, c in seq:
        ev("tap"); page.evaluate("([i,t,k]) => put(i,t,k,420)", [i, t, k])
        if c:
            cap(page, c)
        r.wait(0.95 if i < 6 else 0.8)
    ev("seal"); page.evaluate("need(); cmt('Tía Nora', '¿Y quién trae el pernil? 👀', 0)")
    cap(page, "Falta lo <em>único</em><br>importante 🍖"); r.wait(1.6)
    ev("tick"); page.evaluate("big('5 gaseosas…<br>y 0 pernil 😂')"); r.wait(1.7); page.evaluate("big(null)")
    cap(page, "Cuando la invitación<br><em>reparte</em> por ti 👇"); r.wait(0.3)
    ev("seal"); page.evaluate("sol()"); r.wait(2.6)
    cap(page, FIN.format(n=11)); r.wait(2.8)


def reel_galeria(page, r):
    P = "photo(%s)"
    page.evaluate("photo([['🎂',50,58,80],['👩🏽',30,40],['👵🏻',70,42]], null, 'Partiendo el ponqué', 1, 'linear-gradient(#3a2346,#7a3b52)')")
    r.wait(0.3)
    r.mark("start")
    cap(page, "Revisando las <em>fotos</em><br>de la fiesta 📸")
    r.wait(1.3)
    shots = [
        ("[['👩🏽',28,45],['🧔🏻‍♂️',74,40],['🎈',50,22,44]]", "[74,40,'¿Quién es?']", "La foto con la cumpleañera", 14, 1, None),
        ("[['💃🏽',30,52],['🕺🏾',55,52],['🧔🏻‍♂️',80,38]]", "[80,38,'¿Quién es?']", "La hora loca", 57, 9, ("Dani", "Mami, ¿ese quién es? 🤔", "#f9a8d4")),
        ("[['👵🏻',35,48],['🧔🏻‍♂️',68,46]]", "[68,46,'¿Quién es?']", "Bailando con la abuela", 102, 24, ("Mamá", "Yo pensé que era amigo tuyo 😳", "#86efac")),
        ("[['🍗',40,58,70],['🧔🏻‍♂️',66,40]]", "[66,40,'¿Quién es?']", "Repitiendo pernil", 166, 41, ("Tío Rafa", "Se llevó un tupper pa' la casa 🥡", "#fcd34d")),
        ("[['📸',22,40,40],['👨‍👩‍👧‍👦',45,55,80],['🧔🏻‍♂️',80,50]]", "[80,50,'¿¿Quién es??']", "La foto familiar 🖼️", 230, 63, None),
    ]
    for i, (items, face, lbl, n, cnt, m) in enumerate(shots):
        ev("tap"); page.evaluate(f"photo({items}, {face}, '{lbl}', {n})")
        r.wait(0.45); ev("tick"); page.evaluate(f"count({cnt})")
        if m:
            page.evaluate("([a,b,c]) => msg(a,b,c)", list(m))
        if i == 0:
            cap(page, "Y hay <em>alguien</em><br>en todas 👀")
        if i == 4:
            cap(page, "Hasta en la<br>foto <em>familiar</em> 😂")
        r.wait(1.05 if i < 4 else 1.4)
    page.evaluate("msg(null)")
    ev("seal"); page.evaluate("big('Nadie lo invitó…<br>y sale en 63 😂')"); r.wait(1.8); page.evaluate("big(null)")
    cap(page, "La invitación que<br>dice <em>para quién es</em> 👇"); r.wait(0.3)
    ev("seal"); page.evaluate("sol()"); r.wait(2.6)
    cap(page, FIN.format(n=12)); r.wait(2.8)


def reel_votacion(page, r):
    page.evaluate("add('abu','👵🏻','Casa de la abuela'); add('nora','💁🏽‍♀️','Donde la tía Nora'); add('finca','🌴','La finca del tío')")
    page.evaluate("vote('abu',4); vote('nora',5); vote('finca',3)")
    r.wait(0.2)
    r.mark("start")
    cap(page, "¿<em>Dónde</em> pasamos el 31?<br>La familia vota 🗳️")
    r.wait(1.2)
    steps = [("abu", "👵🏻", "Abuela", "En mi casa no, mijo, que la acabé de pintar 🎨"),
             ("finca", "👨🏾‍🦲", "Tío Rafa", "La finca está sin luz desde octubre 🕯️"),
             ("nora", "💁🏽‍♀️", "Tía Nora", "Yo encantada… pero se me dañó la nevera 🙃")]
    for i, (op, e, w, t) in enumerate(steps):
        ev("tap"); page.evaluate("([e,w,t]) => say(e,w,t)", [e, w, t]); r.wait(0.7)
        ev("tick"); page.evaluate("o => kill(o)", op)
        if i == 0:
            cap(page, "Y empiezan<br>las <em>excusas</em> 😅")
        r.wait(0.85)
    ev("seal"); page.evaluate("add('tu','🏠','En TU casa'); say('💁🏽‍♀️','Tía Nora agregó una opción','“¿Y donde el sobrino? Tiene terraza” 👀')")
    cap(page, "Y aparece una<br><em>opción nueva</em>… 😳"); r.wait(1.1)
    for n in (3, 6, 9, 12):
        ev("tap"); page.evaluate("n => vote('tu', n)", n); r.wait(0.32)
    page.evaluate("win('tu')"); r.wait(0.6)
    ev("seal"); page.evaluate("big('12 votos…<br>y tú ni votaste 😂')"); r.wait(1.8); page.evaluate("big(null)")
    cap(page, "Si es en tu casa,<br>que sea <em>así</em> 👇"); r.wait(0.3)
    ev("seal"); page.evaluate("sol()"); r.wait(2.6)
    cap(page, FIN.format(n=13)); r.wait(2.8)


def reel_nochebuena(page, r):
    r.wait(0.2)
    r.mark("start")
    cap(page, "¿La cena del <em>24</em><br>es en tu casa? 🎄")
    r.wait(1.1)
    x, y = center(page, "#cloth"); tap(page, x, y, "seal"); r.wait(1.3)
    cap(page, "Invita con la<br><em>receta de la abuela</em> 📖")
    for i in range(4):
        tap(page, 300, 380, "tap"); r.wait(0.95 if i < 3 else 1.3)
    cap(page, "Y cada quien elige<br><em>qué lleva</em> 🍰")
    page.evaluate("for (let i=0;i<9;i++) turn(1)"); r.wait(0.9)
    x, y = center(page, ".s:nth-child(3)")
    ev("tap"); page.evaluate("pickSticker(2)"); r.wait(1.2)
    x, y = center(page, "#ok"); tap(page, x, y, "seal"); r.wait(2.2)
    cap(page, FIN_INV); r.wait(2.8)


def reel_calendario(page, r):
    r.wait(0.2)
    r.mark("start")
    cap(page, "¿Te <em>comprometiste</em><br>en diciembre? 💍")
    r.wait(1.2)
    cap(page, "Tus invitados ven<br><em>volar los días</em> 📅")
    x, y = center(page, "#go"); tap(page, x, y, "seal"); r.wait(3.3)
    cap(page, "Y arrancan cada<br><em>hoja</em> de la boda")
    for _ in range(3):
        ev("tap"); page.evaluate("tearTop()"); r.wait(1.15)
    cap(page, "Confirman con un<br><em>círculo rojo</em> ⭕")
    x, y = center(page, "#yes"); tap(page, x, y, "tick"); r.wait(2.2)
    cap(page, FIN_INV); r.wait(2.8)


def reel_tarot(page, r):
    r.wait(0.2)
    r.mark("start")
    cap(page, "¿Qué dicen las cartas<br>de tus <em>30</em>? 🔮")
    r.wait(0.9)
    x, y = center(page, "#deck"); ev("seal"); ripple(page, x, y); page.evaluate("shuffle()"); r.wait(1.5)
    cap(page, "Tus invitados<br><em>eligen una carta</em>")
    for i, c in ((0, None), (1, "La cuenta regresiva<br>en <em>noches de luna</em> 🌙"), (2, "Y el lugar es<br>una <em>constelación</em> ✨")):
        page.evaluate("closeCard()"); r.wait(0.25)
        x, y = center(page, f".cd[data-i='{i}']"); ripple(page, x, y); page.evaluate(f"pick({i})")
        if c:
            cap(page, c)
        r.wait(1.9 if i else 1.5)
    page.evaluate("closeCard()"); r.wait(0.25)
    x, y = center(page, ".cd[data-i='4']"); ripple(page, x, y); page.evaluate("pick(4)"); r.wait(1.0)
    cap(page, "Confirman llevando<br>su carta <em>al altar</em> 🕯️")
    ev("tick"); page.evaluate("place('yes')"); r.wait(2.3)
    cap(page, FIN_INV); r.wait(2.8)


def reel_tesoro(page, r):
    r.wait(0.2)
    r.mark("start")
    cap(page, "Al cumple de Tomás<br>se invita <em>en botella</em> 🍾")
    r.wait(1.1)
    x, y = center(page, "#bottle"); tap(page, x, y, "seal"); r.wait(2.0)
    cap(page, "Es un <em>mapa del tesoro</em><br>de isla en isla 🗺️")
    for i in (1, 2):
        x, y = center(page, "#next"); tap(page, x, y, "tap"); r.wait(1.9)
        if i == 1:
            cap(page, "El barco cuenta<br>los <em>días</em> ⛵")
    cap(page, "Cavan en la <em>X</em><br>para ver dónde es ⛏️")
    for _ in range(3):
        x, y = center(page, "#xs"); tap(page, x, y, "tick"); r.wait(0.45)
    r.wait(1.1)
    x, y = center(page, "#next"); tap(page, x, y, "tap"); r.wait(1.6)
    cap(page, "Y confirman<br><em>izando la bandera</em> 🏴‍☠️")
    x, y = center(page, "#crew button:nth-child(1)"); ev("tap"); ripple(page, x, y); page.evaluate("pickCrew('loro')"); r.wait(0.5)
    ev("seal"); page.evaluate("hoist(900)"); r.wait(2.0)
    cap(page, FIN_INV); r.wait(2.8)


R5.REELS.update({
    "hoja": (f"{REPO}/tools/escenas/hoja-quien-lleva/index.html", reel_hoja),
    "galeria": (f"{REPO}/tools/escenas/galeria-desconocido/index.html", reel_galeria),
    "votacion": (f"{REPO}/tools/escenas/votacion-31/index.html", reel_votacion),
    "nochebuena": (f"{REPO}/invitaciones/nochebuena-recetario/index.html", reel_nochebuena),
    "calendario": (f"{REPO}/invitaciones/calendario-boda-2027/index.html", reel_calendario),
    "tarot": (f"{REPO}/invitaciones/tarot-30/index.html", reel_tarot),
    "tesoro": (f"{REPO}/invitaciones/mapa-tesoro/index.html", reel_tesoro),
})
R5.STYLE.update({
    "hoja": ("rgba(23,84,54,.94)", "#FFE07A"),
    "galeria": ("rgba(20,20,20,.92)", "#FFD84D"),
    "votacion": ("rgba(46,18,104,.94)", "#FFCF3F"),
    "nochebuena": ("rgba(122,22,30,.93)", "#F3D27A"),
    "calendario": ("rgba(20,20,20,.92)", "#FF5A4E"),
    "tarot": ("rgba(28,24,70,.94)", "#E8C977"),
    "tesoro": ("rgba(74,47,27,.94)", "#FFD27A"),
})

if __name__ == "__main__":
    R5.main(sys.argv[1])
