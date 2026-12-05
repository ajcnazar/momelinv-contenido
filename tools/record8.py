"""Semana 7-13 dic 2026: serie de humor partes 4-6 (escenas nuevas) + reels de vinilo-boda y raspa-fin-de-ano.
Uso: DPR=2 OUT_W=720 OUT_H=1280 python3 record8.py <mesas|llegando|novios|raspa|vinilo>"""
import sys
import record5 as R5
import record as R
from record2 import ev, cap, tap, center

REPO = R5.REPO
FIN = '<span style="font-size:18.5px">Síguenos para la <em>parte {n}</em> 👀</span><br>Comenta <em>INFO</em> 💌'


def reel_mesas(page, r):
    r.wait(0.2)
    r.mark("start")
    cap(page, "El primo: “¿puedo<br>llevar a <em>alguien</em>?” 🙋")
    r.wait(0.9)
    seq = [("Kevin", "🧑🏽", "¿Puedo llevar a alguien? 🙏", [["👩🏻", "Laura"]]),
           ("Yuli", "👩🏻", "Voy con mi novio… y el bebé 👶", [["🧑🏻", "Brayan"], ["👶🏼", "Bebé"]]),
           ("Jair", "🧔🏾", "Mi suegra está de visita, ¿la llevo? 👵", [["👵🏽", "Suegra"]]),
           ("Toño", "👨🏻", "¿Y el perro? Es muy educado 🐶", [["🐶", "Lucas"]]),
           ("Dani", "👩🏽", "Llevo a “unos amigos” 😎", [["🧑🏾", "Pipe"], ["🧑🏼", "El Mono"], ["🤷🏻", "¿?"]])]
    for i, (w, e, t, add) in enumerate(seq):
        ev("tap"); page.evaluate("([w,e,t,a]) => ask(w,e,t,a)", [w, e, t, add])
        if i == 1:
            cap(page, "Y empieza la<br><em>multiplicación</em> 😳")
        r.wait(1.15)
    ev("seal"); page.evaluate("crack(); big('16 / 8 💥')")
    cap(page, "La mesa 7<br><em>no aguantó</em> 💥"); r.wait(1.6); page.evaluate("big(null)")
    cap(page, "Lo que salva<br><em>la mesa</em> 👇"); r.wait(0.3)
    ev("seal"); page.evaluate("sol()"); r.wait(2.6)
    cap(page, FIN.format(n=5)); r.wait(2.8)


def reel_llegando(page, r):
    r.wait(0.2)
    r.mark("start")
    cap(page, "Cuando el primo dice<br>“<em>ya voy llegando</em>” 🏃")
    r.wait(0.9)
    ev("tap"); page.evaluate("st('7:00','“Ya salí” 🏃'); eta('5 min', false, 8)"); r.wait(1.3)
    ev("tap"); page.evaluate("st('7:45','“Estoy a 5 minuticos”'); mv(78,318); eta('5 min', false, 10)")
    cap(page, "El punto <em>no se ha<br>movido</em> 🫠"); r.wait(1.4)
    ev("tap"); page.evaluate("st('8:30','“Voy por la 72” 🛵'); mv(196,238); eta('38 min', true, 40)"); r.wait(1.3)
    ev("tap"); page.evaluate("st('9:20','“Ya casi… me paré a comer” 🍗'); eta('1 h 10', true, 45)"); r.wait(1.4)
    ev("seal"); page.evaluate("st('10:52','“¿Ya partieron el ponqué?” 🎂'); mv(300,150); eta('Llegó', true, 100); big('10:52 p.m. 🫠')")
    cap(page, "Llegó cuando ya se<br><em>acabó el ponqué</em> 🎂"); r.wait(1.8); page.evaluate("big(null)")
    cap(page, "Lo que <em>sí</em> funciona 👇"); r.wait(0.3)
    ev("seal"); page.evaluate("sol()"); r.wait(2.6)
    cap(page, FIN.format(n=6)); r.wait(2.8)


def reel_novios(page, r):
    r.wait(0.2)
    r.mark("start")
    cap(page, "Organizar la boda:<br><em>ella vs él</em> 💍")
    polls = [("¿Cuántos invitados?", "180 💐 “mínimo”", "Los de siempre (40) 🍻", 78, 22, "a", None),
             ("¿Música?", "Orquesta en vivo 🎺", "El parlante del primo 🔊", 64, 36, "a", None),
             ("¿Presupuesto?", "El soñado ✨", "El que hay 💸", 31, 69, "b", "Y el presupuesto…<br>gana <em>la realidad</em> 💸"),
             ("¿Cómo invitamos?", "Papel, lacre y cajita 🎀", "Un audio en el grupo 🎤", 50, 50, None, None)]
    for q, a, b, pa, pb, w, c in polls:
        ev("tick"); page.evaluate("([q,a,b]) => poll(q,a,b)", [q, a, b]); r.wait(0.7)
        ev("tap"); page.evaluate("([a,b,w]) => vote(a,b,w)", [pa, pb, w])
        if c:
            cap(page, c)
        r.wait(1.15)
    ev("tick"); page.evaluate("poll('¿Quién decide al final?', 'Ella 👰🏻', 'Él 🤵🏽')"); r.wait(0.8)
    ev("seal"); page.evaluate("vote(0,0,null); big('La suegra 👵🏻<br>100 %')")
    cap(page, "Y al final decide…<br><em>la suegra</em> 😂"); r.wait(1.8); page.evaluate("big(null)")
    cap(page, "En lo único que<br><em>están de acuerdo</em> 👇"); r.wait(0.3)
    ev("seal"); page.evaluate("sol()"); r.wait(2.6)
    cap(page, FIN.format(n=7)); r.wait(2.8)


def reel_raspa(page, r):
    r.wait(0.3)
    r.mark("start")
    cap(page, "Raspa y gana…<br>¡<em>tu invitación</em>! 🎟️")
    r.wait(0.5)
    ev("tap"); page.evaluate("autoScratch('z0', 1300)"); ev("seal"); r.wait(1.0)
    cap(page, "Raspas cada casilla:<br><em>cuándo, dónde, qué</em>")
    for z in ["z1", "z2", "z3"]:
        ev("tap"); page.evaluate("z => autoScratch(z, 850)", z); r.wait(0.35)
    cap(page, "El tablero cuenta<br>hasta <em>las 12</em> 🎆")
    for _ in range(3):
        ev("tick"); r.wait(0.65)
    cap(page, "Y confirman<br><em>deslizando</em> →"); r.wait(0.3)
    ev("seal"); page.evaluate("autoSlide(900)"); r.wait(2.0)
    cap(page, "Fiesta de fin de año 🥂<br>Comenta <em>INFO</em> 💌"); r.wait(2.8)


def reel_vinilo(page, r):
    r.wait(0.2)
    r.mark("start")
    cap(page, "Una boda que se abre<br>como un <em>vinilo</em> 💿")
    r.wait(0.6)
    x, y = center(page, "#play"); tap(page, x, y, "seal"); r.wait(2.7)
    cap(page, "La aguja cae y corre<br>la <em>cuenta regresiva</em> ⏳"); r.wait(1.7)
    for i, (txt, w) in enumerate([("El orden de la noche,<br>como <em>créditos</em> 🎶", 1.9),
                                  ("Y el <em>Lado B</em>:<br>cómo llegar 🚗", 2.4)], start=1):
        x, y = center(page, f"#tracks li[data-ep='{i}']"); tap(page, x, y, "tap")
        cap(page, txt); r.wait(w)
    x, y = center(page, "#tracks li[data-ep='3']"); tap(page, x, y, "tap")
    cap(page, "Para confirmar:<br><em>mantén presionado</em> ❤"); r.wait(0.9)
    x, y = center(page, "#hold"); page.mouse.move(x, y); ev("tick"); page.mouse.down(); r.wait(1.6); page.mouse.up()
    ev("seal"); r.wait(1.5)
    cap(page, "Bodas 2027 💍<br>Comenta <em>INFO</em> 💌"); r.wait(2.8)


R5.REELS.update({
    "mesas": (f"{REPO}/tools/escenas/plano-mesas/index.html", reel_mesas),
    "llegando": (f"{REPO}/tools/escenas/ya-voy-llegando/index.html", reel_llegando),
    "novios": (f"{REPO}/tools/escenas/encuesta-novios/index.html", reel_novios),
    "raspa": (f"{REPO}/invitaciones/raspa-fin-de-ano/index.html", reel_raspa),
    "vinilo": (f"{REPO}/invitaciones/vinilo-boda/index.html", reel_vinilo),
})
R5.STYLE.update({
    "mesas": ("rgba(59,74,122,.93)", "#FFD9A8"),
    "llegando": ("rgba(28,27,34,.9)", "#8FB2FF"),
    "novios": ("rgba(52,28,90,.9)", "#FFE27A"),
    "raspa": ("rgba(20,14,26,.92)", "#F5C542"),
    "vinilo": ("rgba(74,46,30,.92)", "#F2B35A"),
})

if __name__ == "__main__":
    R5.main(sys.argv[1])
