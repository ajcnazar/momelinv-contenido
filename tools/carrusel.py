"""Genera carruseles Momelinv 1080x1350 (HTML -> JPG con Playwright)."""
import os, sys
from playwright.sync_api import sync_playwright

FONTS = "https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,500;0,600;0,700;1,500;1,600&family=Jost:wght@300;400;500;600&display=swap"

CSS = """
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1350px}
body{background:#F8F2EC;color:#5B463F;font-family:Jost,sans-serif;position:relative;overflow:hidden}
.frame{position:absolute;inset:44px;border:2px solid #C9A36B;border-radius:28px}
.frame:after{content:"";position:absolute;inset:12px;border:1px solid rgba(201,163,107,.45);border-radius:20px}
.blob{position:absolute;border-radius:50%;background:#D4B0A0;opacity:.22}
.top{position:absolute;top:96px;left:110px;right:110px;display:flex;justify-content:space-between;font:500 24px Jost;letter-spacing:.32em;color:#C9A36B}
.wrap{position:absolute;top:190px;left:120px;right:120px;bottom:190px;display:flex;flex-direction:column;justify-content:center}
.foot{position:absolute;bottom:96px;left:110px;right:110px;display:flex;justify-content:space-between;align-items:center;font:400 26px Jost;color:#5B463F;opacity:.8}
.foot b{font-weight:500;color:#C9A36B}
h1{font:600 108px/1.02 'Cormorant Garamond',serif;color:#5B463F}
h1 em,h2 em{font-style:italic;color:#C9A36B;font-weight:600}
h2{font:600 84px/1.05 'Cormorant Garamond',serif;margin-bottom:34px}
.kick{font:500 28px Jost;letter-spacing:.28em;text-transform:uppercase;color:#D4B0A0;margin-bottom:28px}
.sub{font:300 40px/1.4 Jost;margin-top:40px}
p{font:300 38px/1.5 Jost}
p strong{font-weight:500}
.rule{width:140px;height:3px;background:#C9A36B;margin:38px 0}
.num{font:600 230px/0.8 'Cormorant Garamond',serif;color:#D4B0A0;opacity:.9;margin-bottom:10px}
.pill{display:inline-block;align-self:flex-start;background:#5B463F;color:#F8F2EC;font:500 30px Jost;padding:18px 34px;border-radius:999px;margin-top:44px;letter-spacing:.02em}
.pill.r{background:#D4B0A0;color:#5B463F}
.quote{background:#fff;border:2px solid #E8D6C4;border-radius:30px;padding:56px 54px;position:relative;box-shadow:0 18px 40px rgba(91,70,63,.08)}
.quote:before{content:"“";position:absolute;top:-70px;left:30px;font:700 200px 'Cormorant Garamond';color:#D4B0A0}
.quote p{font:500 italic 50px/1.3 'Cormorant Garamond',serif;font-style:italic}
.dots{display:flex;gap:22px;margin:34px 0 10px}
.dots span{width:84px;height:84px;border-radius:50%;border:4px solid #fff;box-shadow:0 6px 18px rgba(91,70,63,.18)}
.center{text-align:center;align-items:center}
.handle{font:600 italic 92px 'Cormorant Garamond';color:#5B463F}
.big{font:600 150px/1 'Cormorant Garamond';color:#C9A36B;letter-spacing:.04em}
.list{list-style:none;margin-top:10px}
.list li{font:300 38px/1.4 Jost;padding:18px 0 18px 64px;position:relative;border-bottom:1px solid rgba(201,163,107,.35)}
.list li:before{content:"✦";position:absolute;left:8px;top:18px;color:#C9A36B}
.bars{margin-top:10px}
.bars .b{margin:0 0 22px}
.bars .b div{display:flex;justify-content:space-between;font:400 32px Jost;margin-bottom:8px}
.bars .b div b{font:600 34px Jost;color:#C9A36B}
.bars .b i{display:block;height:20px;border-radius:10px;background:#D4B0A0}
.emo{width:190px;height:190px;border-radius:50%;background:#fff;border:3px solid #E8D6C4;display:flex;align-items:center;justify-content:center;font-size:110px;box-shadow:0 18px 40px rgba(91,70,63,.1);margin-bottom:30px;position:relative}
.emo span{position:absolute;right:-14px;top:-10px;width:70px;height:70px;border-radius:50%;background:#5B463F;color:#F8F2EC;font:600 40px/70px 'Cormorant Garamond';text-align:center}
.sol{margin-top:40px;background:#fff;border-left:8px solid #C9A36B;border-radius:18px;padding:24px 28px;font:300 32px/1.4 Jost}
.steps div{display:flex;align-items:center;gap:30px;margin:26px 0}
.steps span{flex:none;width:90px;height:90px;border-radius:50%;background:#5B463F;color:#F8F2EC;font:600 54px/90px 'Cormorant Garamond';text-align:center}
.steps p{font-size:40px}
.dates div{background:#fff;border:2px solid #E8D6C4;border-radius:26px;padding:30px 36px;margin:22px 0}
.dates small{display:block;font:600 24px Jost;letter-spacing:.25em;color:#C9A36B}
.dates b{display:block;font:600 58px/1.1 'Cormorant Garamond';margin:6px 0}
.dates span{font:300 32px Jost}
.sol b{display:block;font:600 22px Jost;letter-spacing:.22em;color:#C9A36B;margin-bottom:6px}
"""


def page_html(body, i, n, swipe=True):
    foot_r = "Desliza →" if swipe and i < n else ""
    return f"""<!doctype html><html><head><meta charset=utf-8><link href="{FONTS}" rel=stylesheet><style>{CSS}</style></head>
<body><div class=blob style="width:520px;height:520px;right:-180px;top:-160px"></div>
<div class=blob style="width:380px;height:380px;left:-150px;bottom:-120px;opacity:.16"></div>
<div class=frame></div>
<div class=top><span>MOMELINV</span><span>{i:02d} / {n:02d}</span></div>
<div class=wrap>{body}</div>
<div class=foot><span><b>@momelinv</b> · invitaciones digitales</span><span>{foot_r}</span></div></body></html>"""


CLOSE = """<div class="center" style="display:flex;flex-direction:column;align-items:center;text-align:center">
<div class=kick>¿Te sirvió? Guárdalo 📌</div>
<div style="font:300 40px Jost;margin-bottom:10px">Síguenos</div>
<div class=handle>@momelinv</div>
<div class=rule style="margin:44px auto"></div>
<p>Invitaciones digitales e interactivas<br>para bodas, XV años y cumpleaños</p>
<div style="margin-top:60px;font:400 36px Jost">Comenta</div>
<div class=big>INFO</div>
<div style="font:300 34px Jost;margin-top:14px">y te enviamos precios 💌</div></div>"""


def theme(n, name, dots, idea):
    d = "".join(f'<span style="background:{c}"></span>' for c in dots)
    return f"""<div class=num>{n}</div><h2>{name}</h2><div class=dots>{d}</div><div class=rule></div><p>{idea}</p>"""


def step(when, title, text, tag=None):
    t = f'<div class="pill r">{tag}</div>' if tag else ""
    return f"""<div class=kick>{when}</div><h2>{title}</h2><div class=rule></div><p>{text}</p>{t}"""


def frase(kind, txt):
    return f"""<div class=kick>{kind}</div><div class=quote><p>{txt}</p></div>
<p style="margin-top:46px;font-size:32px;opacity:.85">Cópiala tal cual o ajústala a tu estilo ✨</p>"""


CARRUSELES = {
    "cronograma": [
        """<div class=kick>Bodas · XV · Cumpleaños</div><h1>¿Cuándo<br>enviar tu<br><em>invitación?</em></h1>
<p class=sub>El cronograma que nadie te dice<br>(y que evita invitados perdidos)</p><div><span class=pill>Guárdalo 📌</span></div>""",
        step("8 a 10 semanas antes", "Avisa la <em>fecha</em>", "Un mensaje de “reserva la fecha”, sobre todo si tienes invitados que viajan o el evento es en temporada alta.", "Bodas"),
        step("6 semanas antes", "Envía la <em>invitación</em>", "<strong>Bodas:</strong> 6 semanas antes.<br><strong>XV y cumpleaños:</strong> 3 a 4 semanas antes.<br>Así nadie dice “no me enteré”."),
        step("3 semanas antes", "Cierra las <em>confirmaciones</em>", "Pon una fecha límite para confirmar. Con confirmación por WhatsApp llevas la lista sin perseguir a nadie."),
        step("1 semana antes", "Manda el <em>recordatorio</em>", "Hora, ubicación y código de vestimenta. Con una invitación digital solo reenvías el mismo link 📲"),
        step("Temporada de fiestas", "Diciembre se llena <em>rápido</em>", "Si tu evento es en diciembre o enero, adelanta todo <strong>2 semanas</strong>: la agenda de tus invitados se llena de novenas, grados y viajes.", "Tip extra"),
        CLOSE,
    ],
    "temas-xv": [
        """<div class=kick>Ideas para quinceañeras</div><h1>5 temas para<br>tus <em>XV años</em><br>que enamoran</h1>
<p class=sub>Con paleta de colores incluida.<br>Guárdalo y muéstraselo a tu mamá 💛</p><div><span class=pill>Desliza para verlos</span></div>""",
        theme("1", "Jardín <em>encantado</em>", ["#8FA98A", "#F3EEE2", "#C9A36B", "#E9C6C0"], "Mariposas, flores y verde salvia. En la invitación: pétalos que caen y mariposas que vuelan al tocar la pantalla."),
        theme("2", "Princesa <em>de cuento</em>", ["#E8C5CF", "#FFFFFF", "#C9A36B", "#B98FA0"], "Corona, castillo y vestido de gala. Ideal para una entrada con carruaje o vals de película."),
        theme("3", "Una noche <em>en París</em>", ["#D4B0A0", "#1F1F1F", "#F8F2EC", "#C9A36B"], "Rosa empolvado, negro y dorado. Torre Eiffel, macarons y luces cálidas."),
        theme("4", "Cielo de <em>estrellas</em>", ["#1E2A4A", "#C9A36B", "#8E9CC8", "#F2EBDD"], "Azul noche y dorado. Luna, constelaciones y una cuenta regresiva que brilla."),
        theme("5", "Baile de <em>máscaras</em>", ["#6B1E2E", "#C9A36B", "#1A1A1A", "#E7D7C1"], "Vino tinto y dorado, misterio y elegancia. Pide antifaz en el código de vestimenta."),
        CLOSE,
    ],
    "frases-sobres": [
        """<div class=kick>Sin pena y con elegancia</div><h1>Frases para<br>pedir <em>lluvia<br>de sobres</em></h1>
<p class=sub>Para bodas, XV y cumpleaños.<br>Cópialas y úsalas en tu invitación ✨</p><div><span class=pill>Guárdalo 📌</span></div>""",
        frase("Para bodas", "Tu presencia es nuestro mejor regalo. Si además deseas tener un detalle con nosotros, una lluvia de sobres nos ayudará a empezar esta nueva etapa."),
        frase("Para bodas", "Ya tenemos casa, cariño y muchas ganas de celebrar… si quieres sumarte a nuestros sueños, tendremos un buzón de sobres esperándote 💌"),
        frase("Para XV años", "Lo más importante para mí es que estés en mi noche soñada. Si quieres regalarme algo, me encantaría una lluvia de sobres."),
        frase("Para cumpleaños", "Tu compañía es el mejor regalo. Si deseas traer un detalle, habrá una cajita de sobres en la entrada."),
        """<div class=kick>El truco</div><h2>Va en la invitación,<br><em>no en el chat</em></h2><div class=rule></div>
<ul class=list><li>Dale su propia sección, con un ícono bonito</li><li>Usa un tono cálido, nunca de cobro</li><li>Si quieres, agrega tu Nequi o cuenta para quien no pueda ir</li></ul>""",
        CLOSE,
    ],
}


CLOSE2 = CLOSE.replace("para bodas, XV años y cumpleaños", "para bodas, cumpleaños, grados y más")


def close_q(q):
    return CLOSE2.replace('<div class=kick>¿Te sirvió? Guárdalo 📌</div>', f'<div class=kick>{q}</div>')


def bars(rows):
    h = "".join(f'<div class=b><div><span>{n}</span><b>{v} %</b></div><i style="width:{v*2}%"></i></div>' for n, v in rows)
    return f'<div class=bars>{h}</div>'


def tipo(n, emoji, name, txt, sol):
    return f"""<div class=emo>{emoji}<span>{n}</span></div><h2>{name}</h2><p>{txt}</p>
<div class=sol><b>SOLUCIÓN</b>{sol}</div>"""


CARRUSELES.update({
    "presupuesto": [
        """<div class=kick>Bodas · Cumpleaños · Grados</div><h1>¿En qué se va<br><em>la plata</em><br>de tu fiesta?</h1>
<p class=sub>La repartición que usan los organizadores,<br>en porcentajes 💸</p><div><span class=pill>Guárdalo 📌</span></div>""",
        """<div class=kick>Así se reparte (aprox.)</div><h2>Tu presupuesto<br>en <em>7 partes</em></h2>""" + bars([
            ("Comida y bebida", 40), ("Lugar", 15), ("Música y animación", 10), ("Fotos y video", 10),
            ("Decoración", 10), ("Imprevistos", 10), ("Invitaciones y detalles", 5)]),
        step("La parte más grande", "Comida y bebida: <em>40 %</em>", "Es lo que más recuerdan tus invitados. Cotiza <strong>por persona</strong> y multiplica por los que confirmaron, no por los que invitaste.", "Tip"),
        step("Nadie lo planea", "Guarda el <em>10 %</em> para imprevistos", "Siempre aparece algo: hielo extra, transporte, una hora más de música o la mesa que faltó. Si no lo usas, ¡mejor!"),
        """<div class=kick>Sin que se note</div><h2>3 formas de <em>ahorrar</em></h2><div class=rule></div>
<ul class=list><li>Haz la fiesta un viernes o domingo: los lugares suelen cobrar menos</li><li>Menos invitados, mejor atendidos</li><li>Invitación digital: cero impresión y cero mensajería</li></ul>""",
        step("El truco de los que saben", "Presupuesta con <em>confirmados reales</em>", "Cada plato de más es plata perdida. Con confirmación por invitado sabes exactamente cuántos van antes de pagar el catering."),
        close_q("¿Te sirvió? Guárdalo 📌"),
    ],
    "tipos-invitados": [
        """<div class=kick>Todos tenemos uno 😂</div><h1>Los 5 invitados<br>que <em>nunca faltan</em><br>en una fiesta</h1>
<p class=sub>¿Cuál tienes en tu familia?<br>Etiquétalo sin miedo 👇</p><div><span class=pill>Desliza →</span></div>""",
        tipo("1", "🙋", "El <em>“¿puedo llevar<br>a alguien?”</em>", "Confirmó 1 y llega con 3. Uno es “un amigo que está de visita”.", "Escribe los cupos por invitación: “Familia Ríos · 2 cupos”."),
        tipo("2", "👻", "El <em>fantasma</em>", "Nunca respondió el mensaje… pero aparece en la foto de grupo.", "Fecha límite y un botón para confirmar con un toque."),
        tipo("3", "⏰", "El que llega<br><em>antes que el DJ</em>", "Te encuentra en chanclas inflando globos. Termina ayudando con las mesas.", "Pon el itinerario con horarios claros en la invitación."),
        tipo("4", "🍱", "El del <em>táper</em>", "Se lleva medio ponqué “para los de la casa” y un plato de arroz para mañana.", "Ninguna. Este es patrimonio de la familia 😂"),
        tipo("5", "💨", "El que confirma<br><em>y no llega</em>", "Dijo “fijo voy”. Su plato y su silla lo siguen esperando.", "Un recordatorio una semana antes, con el mismo link."),
        close_q("¿Cuál eres tú? 1, 2, 3, 4 o 5 👇"),
    ],
    "ninos-si-o-no": [
        """<div class=kick>Etiqueta para anfitriones</div><h1>¿Niños<br><em>sí o no</em><br>en tu fiesta?</h1>
<p class=sub>Cómo decirlo en la invitación<br>sin que nadie se ofenda</p><div><span class=pill>Guárdalo 📌</span></div>""",
        """<div class=kick>Paso 1</div><h2>Decide primero,<br><em>comunica después</em></h2><div class=rule></div>
<ul class=list><li>Fiesta familiar: todos invitados</li><li>Solo adultos</li><li>Solo los niños de la familia cercana</li></ul>
<p style="margin-top:34px;font-size:34px">Elige una y aplícala igual para todos: <strong>las excepciones son las que ofenden.</strong></p>""",
        frase("Si es solo para adultos", "Queremos que esta noche también sea para que ustedes la disfruten: la celebración será solo para adultos. ¡Gracias por entender! 💛"),
        frase("Si los niños sí van", "¡Los más pequeños también están invitados! Habrá un espacio con actividades para que ellos se diviertan 🎈"),
        step("Paso 2", "Escribe <em>los nombres</em>", "La invitación dice a quién se invita: <strong>“Carlos y Ana”</strong> o <strong>“Familia Gómez · 4 cupos”</strong>. Así nadie asume que van todos.", "Clave"),
        """<div class=kick>Si alguien pregunta…</div><h2>Responde <em>con cariño</em></h2><div class=rule></div>
<ul class=list><li>Sin dar mil explicaciones</li><li>Ofrece algo: “te guardo ponqué para los niños”</li><li>No hagas excepciones de última hora</li></ul>""",
        close_q("¿Niños sí o no? Te leemos 👇"),
    ],
})


def error(n, title, bad, good):
    return f"""<div class=kick>Error {n} de 7</div><h2>{title}</h2><div class=rule></div><p>{bad}</p>
<div class=sol><b>MEJOR ASÍ</b>{good}</div>"""


SORTEO_CLOSE = """<div class="center" style="display:flex;flex-direction:column;align-items:center;text-align:center">
<div class=kick>¿A quién etiquetas? 👇</div>
<div style="font:300 40px Jost;margin-bottom:10px">Síguenos</div>
<div class=handle>@momelinv</div>
<div class=rule style="margin:44px auto"></div>
<p>Dale like, etiqueta a 2 amigos con fiesta<br>y ya estás participando 🎁</p>
<div style="margin-top:56px;font:400 36px Jost">¿Quieres precios ya? Comenta</div>
<div class=big>INFO</div></div>"""

CARRUSELES.update({
    "sorteo": [
        """<div class=kick>🎁 Sorteo · Diciembre 2026</div><h1>Gana tu<br><em>invitación<br>digital</em></h1>
<p class=sub>Para tu evento de diciembre o enero:<br>boda, cumpleaños, grado, novena, baby shower…</p><div><span class=pill>Desliza para participar →</span></div>""",
        """<div class=kick>El premio</div><h2>1 invitación digital<br><em>Momelinv</em></h2><div class=rule></div>
<ul class=list><li>Diseño animado para tu evento</li><li>Ubicación, cuenta regresiva y confirmación</li><li>Para un evento de diciembre o enero</li></ul>
<p style="margin-top:30px;font-size:30px;opacity:.85">No es canjeable por dinero.</p>""",
        """<div class=kick>Cómo participar</div><h2>3 pasos y <em>listo</em></h2>
<div class=steps><div><span>1</span><p>Sigue a <strong>@momelinv</strong></p></div><div><span>2</span><p>Dale <strong>like</strong> a este post ❤️</p></div><div><span>3</span><p>Etiqueta a <strong>2 amigos</strong> que tengan fiesta</p></div></div>
<div class=sol style="margin-top:44px"><b>PARTICIPACIONES</b>Cada comentario con 2 etiquetas = 1 participación. ¡Puedes comentar varias veces!</div>""",
        """<div class=kick>Fechas</div><h2>Apúntalo <em>✍️</em></h2><div class=rule></div>
<div class=dates><div><small>CIERRA</small><b>Domingo 13 de diciembre</b><span>11:59 p.m. (hora Colombia)</span></div>
<div><small>GANADOR</small><b>Lunes 14 de diciembre</b><span>Lo anunciamos en nuestras historias</span></div></div>""",
        """<div class=kick>Condiciones</div><h2>Lo <em>importante</em></h2><div class=rule></div>
<ul class=list><li>Solo para Colombia</li><li>Premio: 1 invitación digital, no canjeable por dinero</li><li>Contactamos al ganador por mensaje directo desde @momelinv</li></ul>
<p style="margin-top:34px;font-size:27px;line-height:1.45;opacity:.85">Este sorteo no está patrocinado, avalado ni administrado por Instagram ni Meta.</p>""",
        SORTEO_CLOSE,
    ],
    "errores-invitar": [
        """<div class=kick>Bodas · Cumpleaños · Grados · Novenas</div><h1>7 errores<br>al <em>invitar</em></h1>
<p class=sub>(que te llenan el WhatsApp<br>de preguntas 😩)</p><div><span class=pill>Guárdalo 📌</span></div>""",
        error(1, "“Es en <em>la noche</em>”", "Sin hora exacta, cada quien llega cuando quiere… y el primero llega antes que el DJ.", "Hora de llegada y un pequeño itinerario: recepción, comida, fiesta."),
        error(2, "La dirección <em>escrita</em> y ya", "“¿Por dónde es que queda?” x20. Y la tía perdida en otro barrio.", "Un botón que abre la ubicación en Maps + una referencia (“frente al parque”)."),
        error(3, "No decir <em>a quién</em> invitas", "Invitas a Carlos y llegan Carlos, la novia y la suegra.", "Nombres o cupos en cada invitación: “Familia Ruiz · 3 cupos”."),
        error(4, "Sin fecha <em>para confirmar</em>", "La semana antes no sabes si son 30 o 60… y el catering necesita el número.", "Fecha límite visible y confirmar con un toque."),
        error(5, "Olvidar el <em>código de vestimenta</em>", "“¿Es formal?”, “¿puedo ir en tenis?”, “¿de qué color no?”.", "Dilo claro: elegante, casual, playa… y el color reservado si lo hay."),
        error(6, "Mandarla <em>tarde</em>", "En diciembre la agenda se llena de novenas, grados y viajes.", "Bodas: 6 semanas antes. Fiestas de diciembre: mínimo 4 semanas antes."),
        error(7, "Un <em>mensaje eterno</em> en el chat", "Se pierde entre stickers y cadenas de buenos días en 3 minutos.", "Una invitación en un link: todo junto, se reenvía y no se pierde."),
        close_q("¿Cuál error has visto más? 1 al 7 👇"),
    ],
})


CARRUSELES.update({
    "checklist-30-dias": [
        """<div class=kick>Bodas · Cumpleaños · Grados · Fin de año</div><h1>Tu fiesta<br>en <em>30 días</em></h1>
<p class=sub>La checklist para que no se te<br>escape nada (ni nadie) ✅</p><div><span class=pill>Guárdalo 📌</span></div>""",
        step("Día 30", "Lista, lugar y <em>presupuesto</em>", "Haz la lista con <strong>cupos por familia</strong>, separa el lugar y define cuánto vas a gastar (y el 10 % de imprevistos)."),
        step("Día 21", "Manda la <em>invitación</em>", "Con hora, ubicación, código de vestimenta y <strong>fecha límite para confirmar</strong>. En diciembre, mejor antes.", "Clave"),
        step("Día 14", "Comida, música y <em>deco</em>", "Cotiza por persona con los que ya confirmaron. Separa DJ o parlante, mesas, sillas y hielo (siempre falta hielo 🧊)."),
        step("Día 7", "Recordatorio y <em>número final</em>", "Reenvía el mismo link a quienes no han confirmado y pásale el número real al catering."),
        """<div class=kick>Día 1</div><h2>El kit que <em>salva</em><br>la fiesta</h2><div class=rule></div>
<ul class=list><li>Confirma la hora con cada proveedor</li><li>Playlist descargada (por si falla el wifi)</li><li>Cinta, tijeras, encendedor y extensión</li><li>Bolsas de basura y vasos extra</li></ul>""",
        step("El día", "Llega 1 hora antes y <em>delega</em>", "Escoge a alguien que reciba a los invitados y otro que esté pendiente de la comida. Tú: a disfrutar 🥂", "Tip"),
        close_q("¿Para cuándo es tu fiesta? Comenta el mes 👇"),
    ],
    "fin-de-ano-tematicas": [
        """<div class=kick>Fiesta de fin de año 2026</div><h1>5 temáticas<br>para despedir<br>el <em>año</em> 🥂</h1>
<p class=sub>Con paleta de colores incluida.<br>Mándaselo a quien organiza 💛</p><div><span class=pill>Desliza →</span></div>""",
        theme("1", "Noche <em>dorada</em>", ["#1C1A1F", "#C9A36B", "#F3E6C8", "#8C6B3F"], "Negro, dorado y champaña. Luces cálidas, copas brillantes y una cuenta regresiva en grande para las 12."),
        theme("2", "Año nuevo <em>tropical</em>", ["#1F7A5C", "#FF7A59", "#FFD23F", "#F8F2EC"], "Bien costeño: hojas de palma, frutas, cumbia y cócteles de colores. Ideal para terraza o patio."),
        theme("3", "Fiesta de <em>blanco</em>", ["#FFFFFF", "#E9E4DA", "#C9C1B4", "#D4B0A0"], "Todos de blanco para empezar el año en limpio. Flores blancas, velas y detalles en plata o dorado."),
        theme("4", "Disco <em>retro</em>", ["#2B1B4A", "#FF3D8B", "#C0C0C8", "#22D3C5"], "Bola disco, brillantina y éxitos de los 70 y 80. Pide en el código de vestimenta: algo que brille ✨"),
        theme("5", "Cena bajo <em>luces</em>", ["#6E7B3A", "#C2603D", "#F4EDE0", "#E7A83E"], "Mesa larga, guirnaldas de bombillos y comida de la abuela. Perfecta para la familia y los vecinos."),
        """<div class=kick>Bonus 😂</div><h2>Los agüeros que<br><em>van en la invitación</em></h2><div class=rule></div>
<ul class=list><li>12 uvas 🍇 (una por campanada)</li><li>La maleta para darle la vuelta a la cuadra 🧳</li><li>Lentejas en el bolsillo 💰</li><li>Algo amarillo 💛 (ya sabes qué)</li></ul>""",
        close_q("¿Cuál eliges? Comenta del 1 al 5 👇"),
    ],
})


def noches(rows):
    h = "".join(f'<div><b>{n}</b><span>{d}</span><i>{w}</i></div>' for n, d, w in rows)
    return f"""<div style="display:grid;grid-template-columns:1fr 1fr;gap:16px 22px;margin-top:10px">{h}</div>
<style>.wrap div[style*=grid] div{{background:#fff;border:2px solid #E8D6C4;border-radius:22px;padding:16px 20px}}
.wrap div[style*=grid] b{{display:block;font:600 24px Jost;letter-spacing:.2em;color:#C9A36B}}
.wrap div[style*=grid] span{{display:block;font:600 40px/1.1 'Cormorant Garamond'}}
.wrap div[style*=grid] i{{font:300 26px Jost;font-style:normal}}</style>"""


CARRUSELES.update({
    "novena-9-noches": [
        """<div class=kick>Novena en casa · 16 al 24 de diciembre</div><h1>Cómo repartir<br>las <em>9 noches</em><br>de novena 🎄</h1>
<p class=sub>(sin pelear con la familia<br>y sin que nadie diga “no sabía”)</p><div><span class=pill>Guárdalo 📌</span></div>""",
        step("Antes del 16", "Primero, el <em>calendario</em>", "Una noche por casa o por familia. Escríbelo y compártelo <strong>antes de que empiece</strong>: así cada uno sabe cuándo le toca recibir."),
        """<div class=kick>Así se ve repartido (ejemplo)</div><h2 style="margin-bottom:20px">Una noche, <em>una casa</em></h2>""" + noches([
            ("NOCHE 1", "16 dic", "Casa de la abuela"), ("NOCHE 2", "17 dic", "Los primos"), ("NOCHE 3", "18 dic", "Tía Marta"),
            ("NOCHE 4", "19 dic", "Los vecinos"), ("NOCHE 5", "20 dic", "Mi casa 🙋"), ("NOCHE 6", "21 dic", "Los padrinos"),
            ("NOCHE 7", "22 dic", "Tío Rafa"), ("NOCHE 8", "23 dic", "Los del trabajo"), ("NOCHE 9", "24 dic", "Cena de Navidad 🎁")]),
        step("Cada anfitrión", "Qué pone <em>cada casa</em>", "El rezo y los villancicos, la natilla y los buñuelos (o lo que toque esa noche) y, si hay niños, quién lleva los aguinaldos 🍬"),
        """<div class=kick>La invitación de tu noche</div><h2>Lo que <em>no puede faltar</em></h2><div class=rule></div>
<ul class=list><li>La noche y la fecha (“Noche 5 · domingo 20”)</li><li>La hora del rezo: 7:30 p.m. puntual 🙏</li><li>La dirección con ubicación en un toque</li><li>Qué llevar: maracas, pandereta o un plato</li><li>Intercambio de regalos: valor y fecha</li></ul>""",
        frase("Para el grupo de la familia", "Este año la novena viene con calendario 🎄 Toca el link, mira qué noche te toca y confirma si vas. ¡Hay natilla para todos!"),
        step("Tip", "El <em>24</em> va aparte", "La última noche casi siempre se une con la cena de Navidad: ponle su propia invitación con hora de llegada, hora de la cena y si hay intercambio.", "Clave"),
        close_q("¿Qué noche te toca? Comenta del 1 al 9 👇"),
    ],
    "bodas-2027": [
        """<div class=kick>¿Te comprometiste en diciembre? 💍</div><h1>7 tendencias<br>de <em>bodas 2027</em></h1>
<p class=sub>Lo que más están pidiendo las parejas<br>(guárdalo para cuando empieces a planear)</p><div><span class=pill>Desliza →</span></div>""",
        step("Tendencia 1", "Menos invitados, <em>más fiesta</em>", "Bodas de 50 a 90 personas: se gasta mejor por invitado y la fiesta se siente de verdad. La lista corta es la nueva regla."),
        step("Tendencia 2", "Ceremonia al <em>atardecer</em>", "Playa, finca o terraza a la hora dorada (5:00 – 6:00 p.m. en la Costa). Fotos increíbles y menos calor para los invitados 🌅"),
        theme("3", "Colores <em>cálidos</em>", ["#C2603D", "#7C8B4E", "#F3DFA2", "#F8F2EC"], "Terracota, verde oliva y amarillo mantequilla en vez del blanco total. Combinan con flores secas y mesas de madera."),
        step("Tendencia 4", "Invitación <em>digital</em> e interactiva", "Con cuenta regresiva, ubicación en un toque y confirmación por invitado. El papel queda solo para padrinos y abuelos 💌"),
        step("Tendencia 5", "Una boda con <em>identidad</em>", "Comida de la región, la hora loca costeña, el playlist de la pareja y detalles que cuentan su historia. Menos “de catálogo”, más “de ellos”."),
        step("Tendencias 6 y 7", "Video <em>save the date</em> y fin de semana de boda", "Un reel corto para anunciar la fecha y planes antes y después: pre-boda el viernes y brunch o tornaboda el domingo 🥂"),
        """<div class=kick>Si tu boda es en 2027</div><h2>Haz esto <em>ya</em></h2><div class=rule></div>
<ul class=list><li>Elige 2 o 3 fechas posibles</li><li>Haz una lista corta de invitados</li><li>Separa el lugar (los sábados se van primero)</li><li>Manda el save the date 6 a 8 meses antes</li></ul>""",
        close_q("¿Para qué mes es tu boda? Comenta 👇"),
    ],
})


def luz(color, kick, title, items):
    lis = "".join(f"<li>{x}</li>" for x in items)
    return f"""<div style="display:flex;align-items:center;gap:34px;margin-bottom:26px"><div style="flex:none;width:150px;height:150px;border-radius:50%;background:{color};
box-shadow:0 0 0 14px #5B463F,0 0 60px {color}"></div><div><div class=kick style="margin-bottom:10px">{kick}</div><h2 style="margin:0">{title}</h2></div></div>
<ul class=list>{lis}</ul>"""


def fechas(rows, nota=None):
    h = "".join(f'<div><b>{d}</b><span>{n}</span><i>{t}</i></div>' for d, n, t in rows)
    extra = f'<div class=sol style="margin-top:26px"><b>OJO</b>{nota}</div>' if nota else ""
    return f"""<div class=fch>{h}</div>{extra}
<style>.fch div{{display:flex;align-items:baseline;gap:22px;background:#fff;border:2px solid #E8D6C4;border-radius:22px;padding:20px 28px;margin:14px 0}}
.fch b{{flex:none;width:300px;font:600 50px/1 'Cormorant Garamond';color:#5B463F}}.fch span{{font:400 32px Jost;flex:1}}
.fch i{{font:600 22px Jost;font-style:normal;letter-spacing:.12em;color:#C9A36B;text-transform:uppercase}}</style>"""


CARRUSELES.update({
    "semaforo-invitados": [
        """<div class=kick>Bodas · Cumpleaños · Grados · Fin de año</div><h1>El <em>semáforo</em><br>de tu lista de<br>invitados 🚦</h1>
<p class=sub>Para que la lista no se te salga de las manos<br>(ni del presupuesto)</p><div><span class=pill>Guárdalo 📌</span></div>""",
        step("Paso 1", "Escribe a <em>todos</em>, sin filtro", "Familia, amigos, trabajo, vecinos, “los que me invitaron”. Todos en una sola lista. El filtro viene después… con colores."),
        luz("#7DBF6B", "Verde", "Van <em>sí o sí</em>", ["Familia cercana (la que te llama sin motivo)", "Los amigos que ves seguido", "Los que te invitaron a su fiesta este año", "Padrinos y quienes te ayudan a organizar"]),
        luz("#E9C45A", "Amarillo", "Depende del <em>espacio</em>", ["Compañeros de trabajo o de estudio", "Primos y tíos que ves una vez al año", "Amigos de hace años con los que perdiste contacto", "Hijos de los invitados (decide una sola regla)"]),
        luz("#D9614B", "Rojo", "Mejor <em>no</em>", ["El que conociste hace dos semanas", "“Por compromiso” que no te habla en todo el año", "Los ex (sí, aunque “quedaron bien”)", "El amigo del amigo que nadie sabe quién es 👀"]),
        step("Acompañantes", "El “+1” con <em>una regla</em>", "Solo para parejas estables o para quien no va a conocer a nadie. Y dilo en la invitación: <strong>“Pase para 1”</strong> o <strong>“Pase para 2”</strong>, con nombre. Así nadie llega con tres más.", "Clave"),
        """<div class=kick>¿Verde o amarillo? Hazte estas 4 preguntas</div><h2>El test <em>rápido</em></h2><div class=rule></div>
<ul class=list><li>¿Le hablé este año (más allá de un like)?</li><li>¿Lo invitaría si pagara yo su plato?</li><li>¿Me invitó a su fiesta?</li><li>¿Lo voy a extrañar si no está?</li></ul>
<p style="margin-top:30px;font-size:34px">3 o 4 “sí” = verde 🟢 · 2 = amarillo 🟡 · 0 o 1 = rojo 🔴</p>""",
        close_q("¿De qué color es tu primo Kevin? 🟢🟡🔴 Comenta 👇"),
    ],
    "puentes-2027": [
        """<div class=kick>Colombia · calendario 2027 🇨🇴</div><h1>Puentes<br>festivos <em>2027</em><br>para tu evento</h1>
<p class=sub>11 puentes + Semana Santa.<br>Guárdalo antes de escoger fecha 📌</p><div><span class=pill>Desliza →</span></div>""",
        step("Antes de escoger fecha", "¿Puente: <em>sí o no</em>?", "<strong>Sí</strong> si tienes invitados que viajan: tienen un día extra para llegar y volver. <strong>No</strong> si casi todos son de tu ciudad: muchos se van de paseo y los lugares suben de precio."),
        """<div class=kick>Enero a marzo</div><h2 style="margin-bottom:10px">Primeros <em>puentes</em></h2>""" + fechas([
            ("1 – 3 ene", "Año Nuevo", "Puente"), ("9 – 11 ene", "Reyes Magos", "Puente"), ("20 – 22 mar", "San José", "Puente"), ("25 – 28 mar", "Semana Santa", "Jue y vie")],
            "Carnaval de Barranquilla: sábado 6 a martes 9 de febrero. No es festivo nacional, pero en Barranquilla esa semana nadie va a tu fiesta 😅💃"),
        """<div class=kick>Mayo y junio</div><h2 style="margin-bottom:10px">Temporada de <em>puentes seguidos</em></h2>""" + fechas([
            ("1 may", "Día del Trabajo", "Sábado"), ("8 – 10 may", "Ascensión", "Puente"), ("29 – 31 may", "Corpus Christi", "Puente"), ("5 – 7 jun", "Sagrado Corazón", "Puente")],
            "Tres puentes en cinco semanas: si tu boda es en mayo o junio, separa el lugar ya."),
        """<div class=kick>Julio y agosto</div><h2 style="margin-bottom:10px">Mitad de <em>año</em></h2>""" + fechas([
            ("3 – 5 jul", "San Pedro y San Pablo", "Puente"), ("20 jul", "Independencia", "Martes"), ("7 ago", "Batalla de Boyacá", "Sábado"), ("14 – 16 ago", "La Asunción", "Puente")]),
        """<div class=kick>Octubre a diciembre</div><h2 style="margin-bottom:10px">Cierre del <em>año</em></h2>""" + fechas([
            ("16 – 18 oct", "Día de la Raza", "Puente"), ("30 oct – 1 nov", "Todos los Santos", "Puente"), ("13 – 15 nov", "Indep. de Cartagena", "Puente"), ("8 dic", "La Inmaculada", "Miércoles"), ("25 dic", "Navidad", "Sábado")]),
        step("Tip", "El sábado de puente es <em>oro</em>", "Nadie madruga el domingo ni el lunes: ideal para bodas y fiestas grandes. Por eso se reserva primero. Si escoges uno, manda el <strong>save the date</strong> con 6 a 8 meses.", "Bodas 2027"),
        close_q("¿Qué mes escogerías para tu evento? Comenta 👇"),
    ],
})


CARRUSELES.update({
    "paletas-2027": [
        """<div class=kick>Bodas · Cumpleaños · Bautizos · Grados</div><h1>6 paletas<br>para tu fiesta<br><em>2027</em> 🎨</h1>
<p class=sub>Con ideas de qué evento le queda a cada una.<br>Guárdalo para cuando decores 📌</p><div><span class=pill>Desliza →</span></div>""",
        theme("1", "Terracota y <em>oliva</em>", ["#C46A4A", "#8A8F5C", "#E9D8C4", "#5B463F"],
              "Cálida y de atardecer. Para <strong>bodas en finca</strong>, ceremonias al aire libre y aniversarios. Flores secas, barro y madera."),
        theme("2", "Mantequilla y <em>salvia</em>", ["#F3E3A1", "#A9B89A", "#FFFDF6", "#6E7D63"],
              "Suave y fresca. Para <strong>baby shower, bautizos</strong> y brunch de cumpleaños. Queda divina con flores blancas y lino."),
        theme("3", "Caribe y <em>coral</em>", ["#1E7F95", "#F28C73", "#F6E7D2", "#0F3E4F"],
              "La costa en colores. Para <strong>bodas de playa</strong>, cumpleaños en terraza y fiestas de piscina. Palmas, mimbre y velas."),
        theme("4", "Vino y <em>dorado</em>", ["#6E1E2E", "#C9A36B", "#F2E6D8", "#2B1A1E"],
              "Elegante de noche. Para <strong>cumpleaños de 40 y 50</strong>, cenas de empresa y bodas de salón. Terciopelo y copas doradas."),
        theme("5", "Lavanda y <em>plata</em>", ["#B9A7D6", "#D9D9DE", "#F5F1FA", "#5C4E7A"],
              "Delicada y luminosa. Para <strong>primera comunión, grados</strong> y cumpleaños de niñas. Globos perlados y detalles metálicos."),
        theme("6", "Negro y <em>neón</em>", ["#141414", "#FF3DA5", "#35E0D0", "#F7F7F7"],
              "Para bailar hasta tarde. Para <strong>cumpleaños de 30</strong>, despedidas y fiestas de fin de año. Luces, glitter y letreros."),
        step("Tip para que se vea pro", "La regla <em>60 · 30 · 10</em>", "<strong>60 %</strong> un color base (manteles, paredes), <strong>30 %</strong> el segundo (flores, globos) y <strong>10 %</strong> el acento (servilletas, detalles). Y usa la misma paleta en la invitación: así todo se ve de una sola fiesta.", "Clave"),
        close_q("¿Cuál escoges para tu fiesta? Comenta el número 👇"),
    ],
    "frases-incomodas": [
        """<div class=kick>Bodas · Cumpleaños · Grados · Fiestas en casa</div><h1>Cómo decir<br>lo <em>incómodo</em><br>en tu invitación</h1>
<p class=sub>6 frases listas para copiar<br>(sin quedar mal con nadie) 📌</p><div><span class=pill>Desliza →</span></div>""",
        frase("1 · Sin acompañantes", "Hemos preparado tu lugar con mucho cariño. Esta invitación es personal: pase para 1."),
        frase("2 · Que lleguen a tiempo", "La ceremonia empieza puntual a las 7:00 p.m. Llega 15 minutos antes para no perderte la entrada."),
        frase("3 · Fecha límite para confirmar", "Para organizar todo con amor, confírmanos antes del 15 de febrero. Si no confirmas, entenderemos que no podrás acompañarnos."),
        frase("4 · Código de vestimenta", "Código: elegante sport. Ellas, vestido o conjunto; ellos, camisa manga larga. Zapatos cómodos: ¡vamos a bailar!"),
        frase("5 · Celulares en la ceremonia", "Durante la ceremonia, guarda el celular: tenemos fotógrafo. Te esperamos con las manos libres para abrazarnos."),
        frase("6 · Fiesta en casa, cada uno lleva algo", "La casa la ponemos nosotros. Cuéntanos al confirmar qué te animas a traer: bebida, pasabocas o postre 🍰"),
        """<div class=kick>Truco</div><h2>Que lo diga la <em>invitación</em>, no tú</h2><div class=rule></div>
<p>En una invitación digital estas frases van en su sección: <strong>pase para 1 o 2 con nombre</strong>, fecha límite con recordatorio y un formulario donde cada quien dice qué lleva.</p>
<p style="margin-top:24px">Nadie tiene que preguntarte nada por WhatsApp 🙌</p>""",
        close_q("¿Cuál te cuesta más decir? Comenta el número 👇"),
    ],
})


def render(name, outdir):
    slides = CARRUSELES[name]
    os.makedirs(outdir, exist_ok=True)
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": 1080, "height": 1350}, device_scale_factor=1)
        for i, body in enumerate(slides, 1):
            pg.set_content(page_html(body, i, len(slides)), wait_until="networkidle")
            pg.evaluate("document.fonts.ready")
            pg.wait_for_timeout(300)
            pg.screenshot(path=f"{outdir}/{i:02d}.jpg", type="jpeg", quality=92)
        b.close()
    print(name, len(slides))


if __name__ == "__main__":
    render(sys.argv[1], sys.argv[2])
