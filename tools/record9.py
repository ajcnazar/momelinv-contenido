"""Semana 14-20 dic 2026: serie de humor partes 7-9 (escenas nuevas) + reels de menu-empresa y raspa-fin-de-ano v2.
Uso: DPR=2 OUT_W=720 OUT_H=1280 python3 record9.py <marcador|calculadora|camara|menu|raspa2>
raspa2 rehace el reel del 8 dic (Instagram no lo distribuyó: 0 vistas) con otro gancho, orden y música."""
import sys
import record5 as R5
import record as R
from record2 import ev, cap, tap, center

REPO = R5.REPO
FIN = '<span style="font-size:18.5px">Síguenos para la <em>parte {n}</em> 👀</span><br>Comenta <em>INFO</em> 💌'
FIN_INV = '<span style="font-size:18.5px">Síguenos: <em>1 diseño al día</em> 💛</span><br>Comenta <em>INFO</em> 💌'


def reel_marcador(page, r):
    r.wait(0.2)
    r.mark("start")
    cap(page, "Confirmaron <em>40</em>…<br>¿cuántos llegaron? 😂")
    r.wait(1.0)
    seq = [("7:30 P.M.", 40, 2, "🧍🏽", "7:30", "Llega el primero: el que nunca confirma 🙃"),
           ("8:10 P.M.", 40, 9, "👨‍👩‍👧‍👦", "8:10", "Los Pérez: confirmaron 4, llegaron 7"),
           ("8:55 P.M.", 40, 14, "🤷🏻", "8:55", "Llegan 3 que nadie conoce “vinimos con Kevin”"),
           ("9:40 P.M.", 40, 23, "📵", "9:40", "Wilmer: “fijo voy” x3… y el celular apagado")]
    for i, (clk, c, l, ic, t, txt) in enumerate(seq):
        ev("tap"); page.evaluate("([k,c,l,i,t,x]) => { clock(k); score(c,l); feed(i,t,x); }", [clk, c, l, ic, t, txt])
        if i == 1:
            cap(page, "Y el marcador<br>se <em>descuadra</em> 📉")
        r.wait(1.25)
    ev("seal"); page.evaluate("card('r', '🟥 TARJETA ROJA<br>a Wilmer: confirmó 3 veces<br>y no llegó')")
    cap(page, "Tarjeta <em>roja</em><br>para Wilmer 🟥"); r.wait(1.7); page.evaluate("card(null)")
    ev("tick"); page.evaluate("clock('FINAL'); score(40, 31); big('31 de 40…<br>pero 9 sin<br>confirmar 🙈')"); r.wait(1.7); page.evaluate("big(null)")
    cap(page, "El marcador que <em>sí</em><br>cuadra 👇"); r.wait(0.3)
    ev("seal"); page.evaluate("sol()"); r.wait(2.6)
    cap(page, FIN.format(n=8)); r.wait(2.8)


def reel_calculadora(page, r):
    r.wait(0.2)
    r.mark("start")
    cap(page, "El presupuesto de la<br>fiesta: <em>1.500.000</em> 🧮")
    r.wait(0.4)
    items = [("Comida para 30", 900000, None), ("Ponqué", 180000, None), ("Decoración", 250000, "Mija, ya que estamos… ¿y un arco de globos? 🎈"),
             ("Arco de globos 🎈", 320000, None), ("“Unos poquitos más” (+15)", 450000, "Invité a los del grupo de oración 🙏"),
             ("Mariachi sorpresa 🎺", 600000, "¡Y el mariachi! Es una vez en la vida 🥹"),
             ("Hielo (otra vez) 🧊", 90000, None), ("Tarjetas impresas + mensajero", 380000, None)]
    for i, (lbl, amt, m) in enumerate(items):
        ev("tap"); page.evaluate("([l,a]) => line(l,a)", [lbl, amt])
        if m:
            page.evaluate("t => mom(t)", m)
        if i == 2:
            cap(page, "Y empieza el<br>“<em>ya que estamos</em>” 😳")
        if i == 5:
            cap(page, "<em>Mamá</em> no ayuda 😂")
        r.wait(0.95 if i < 6 else 0.75)
    page.evaluate("mom(null)")
    ev("seal"); page.evaluate("press('='); big('3.170.000<br>😱 x2')")
    cap(page, "Se pasó por <em>más<br>del doble</em> 💸"); r.wait(1.8); page.evaluate("big(null)")
    cap(page, "Lo único que <em>no</em><br>se dispara 👇"); r.wait(0.3)
    ev("seal"); page.evaluate("sol()"); r.wait(2.6)
    cap(page, FIN.format(n=9)); r.wait(2.8)


def reel_camara(page, r):
    page.evaluate("who('host', 300, 330, true)")
    r.wait(0.2)
    r.mark("start")
    cap(page, "La fiesta es a las <em>8</em>…<br>y el tío llega a las <em>5</em> 😂")
    page.evaluate("sub('17:12 · Kari todavía en toalla y con rulos 🧖🏻‍♀️')")
    r.wait(0.8)
    ev("tap"); page.evaluate("who('tio', 130, 330, true); sub('17:12 · <b>Llega el tío Gustavo</b> con un regalo 🎁 “¿Llegué temprano?”')")
    r.wait(1.6)
    ev("tick"); page.evaluate("clock(17,48); who('tio', 170, 330); emo('host','🫠'); prop('p1'); sub('17:48 · “Ya que estoy aquí, le ayudo con los globos” 🎈')")
    cap(page, "Y se pone a <em>ayudar</em><br>🎈"); r.wait(1.5)
    ev("tick"); page.evaluate("clock(18,35); who('tio', 215, 330); prop('p2'); banner(); sub('18:35 · Prueba el sonido: “¿sí suena? ¡uno, dos!” 🔊')")
    r.wait(1.5)
    ev("tick"); page.evaluate("clock(19,20); who('tio', 195, 322); prop('p3'); zoom(true); sub('19:20 · Ya va por el segundo plato 🍗 (la comida era a las 9)')")
    cap(page, "Ya va por el<br><em>segundo plato</em> 🍗"); r.wait(1.6)
    ev("tap"); page.evaluate("zoom(false); clock(20,25); who('dj', 90, 330, true); sub('20:25 · <b>Llega el DJ</b>… y el tío ya le pidió 3 canciones 🎧')")
    r.wait(1.4)
    ev("seal"); page.evaluate("big('Llegó 3 horas<br>antes que el DJ 😂')"); r.wait(1.7); page.evaluate("big(null)")
    cap(page, "Lo que evita al<br><em>tío madrugador</em> 👇"); r.wait(0.3)
    ev("seal"); page.evaluate("sol()"); r.wait(2.6)
    cap(page, FIN.format(n=10)); r.wait(2.8)


def reel_menu(page, r):
    r.wait(0.2)
    r.mark("start")
    cap(page, "La invitación de la<br><em>cena de la empresa</em> 🍽️")
    r.wait(1.0)
    x, y = center(page, "#openb"); tap(page, x, y, "seal"); r.wait(1.6)
    cap(page, "Es una <em>carta</em>:<br>cada tiempo, una hora")
    for i in (1, 2, 3):
        x, y = center(page, f".c[data-i='{i}'] button"); tap(page, x, y, "tap"); r.wait(1.15 if i < 3 else 1.9)
    ev("tap"); page.evaluate("sec(4)"); r.wait(0.5)
    page.evaluate("document.querySelector('#send').scrollIntoView({behavior:'smooth', block:'center'})"); r.wait(0.6)
    cap(page, "Y confirman<br><em>pidiendo el plato</em> 🛎️")
    for sel in ("#plato label:nth-child(2)", "#acomp label:nth-child(1)"):
        x, y = center(page, sel); tap(page, x, y, "tick"); r.wait(0.55)
    x, y = center(page, "#send"); tap(page, x, y, "seal"); r.wait(2.2)
    cap(page, FIN_INV); r.wait(2.8)


def reel_raspa2(page, r):
    r.wait(0.3)
    r.mark("start")
    cap(page, "Cuando el <em>31</em> es<br>en tu casa 😅🎆")
    r.wait(1.0)
    cap(page, "Invitas con un<br><em>raspa y gana</em> 🎟️")
    ev("tap"); page.evaluate("autoScratch('z0', 1000)"); ev("seal"); r.wait(1.2)
    cap(page, "Cada casilla<br><em>se raspa</em> 🪙")
    for z in ["z1", "z2", "z3"]:
        ev("tap"); page.evaluate("z => autoScratch(z, 700)", z); r.wait(0.75)
    ev("seal"); page.evaluate("autoSlide(800)")
    cap(page, "Y confirman<br>“<em>cobrando</em>” 💸"); r.wait(2.0)
    cap(page, FIN_INV); r.wait(2.8)


R5.REELS.update({
    "marcador": (f"{REPO}/tools/escenas/marcador-confirmados/index.html", reel_marcador),
    "calculadora": (f"{REPO}/tools/escenas/calculadora-presupuesto/index.html", reel_calculadora),
    "camara": (f"{REPO}/tools/escenas/camara-porteria/index.html", reel_camara),
    "menu": (f"{REPO}/invitaciones/menu-empresa/index.html", reel_menu),
    "raspa2": (f"{REPO}/invitaciones/raspa-fin-de-ano/index.html", reel_raspa2),
})
R5.STYLE.update({
    "marcador": ("rgba(12,26,16,.92)", "#FFC94A"),
    "calculadora": ("rgba(40,40,42,.94)", "#FF9F0A"),
    "camara": ("rgba(10,16,11,.92)", "#C7FFC7"),
    "menu": ("rgba(31,58,44,.93)", "#E9C77B"),
    "raspa2": ("rgba(40,10,44,.92)", "#22D3C5"),
})

if __name__ == "__main__":
    R5.main(sys.argv[1])
