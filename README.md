# Momelinv · contenido

Contenido de Instagram de @momelinv (invitaciones digitales: bodas, XV años, cumpleaños).
Los archivos de `reels/` y `carruseles/` se publican en Instagram desde su enlace público.

## Estructura
- `reels/AAAA-MM-DD-tema.mp4` — reels 1080×1920 con audio.
- `carruseles/AAAA-MM-DD-tema/NN.jpg` — carruseles 1080×1350.
- `audio/` — música propia libre de derechos (vals.mp3, pop.mp3, generadas con vidIQ). `audio/USO.md` registra qué música y efectos lleva cada reel: **no repetir sonido**.
- `invitaciones/CATALOGO.md` — tabla de cada invitación (concepto, apertura, navegación, cuenta regresiva, confirmación, tipografía, reel). **Leerlo antes de crear una nueva: cada invitación debe ser distinta en todas las columnas.**
- `invitaciones/` — invitaciones demo propias (HTML/CSS/JS, solo datos de ejemplo), para grabar reels:
  - `boda-playa/` — boda frente al mar, portada de pase de abordar que se rasga.
  - `novena/` — novena navideña, caja de regalo que se abre, luces y destellos.
  - `cumple-espacial/` — cumpleaños infantil, cohete con cuenta 3-2-1 que despega.
  - `baby-shower/` — baby shower con revelación: globo que explota en confeti.
  - `periodico-40/` — cumpleaños de 40 como periódico: se desdobla, páginas horizontales, cupón que se recorta.
  - `grado-pixel/` — grado en modo videojuego 8 bits: PRESS START, niveles tipo historias, "¿Jugador 2 se une?".
  - `vinilo-boda/` — boda 2027 como disco de vinilo: la aguja cae, lista de pistas, mantener presionado para confirmar.
  - `raspa-fin-de-ano/` — fiesta de fin de año como boleto de raspa y gana: raspar casillas, tablero que voltea, deslizar para cobrar.
  - `menu-empresa/` — cena de fin de año de empresa como carta de restaurante: tapa que se abre, acordeón de tiempos, reloj de arena, servilleta con croquis, comanda que imprime tiquete.
  - `cine-50/` — cumpleaños de 50 como estreno de cine: telón, conteo 3-2-1, boleto que gira en 3D, letrero de neón, elegir butacas.
  - `calendario-boda-2027/` — boda 2027 como taco de calendario de pared: los días vuelan hasta la fecha, se arrancan hojas, señal de carretera, círculo de marcador para confirmar.
  - `nochebuena-recetario/` — cena de Nochebuena como recetario de la abuela: mantel que se quita, libro que pasa páginas, temporizador de horno, frasco con la dirección, sticker de lo que llevas.
  - `tarot-30/` — cumpleaños de 30 como lectura de tarot: barajar, elegir cartas del abanico, luna con números romanos, constelación hasta el lugar, llevar la carta al círculo de velas.
  - `mapa-tesoro/` — cumpleaños infantil como mapa del tesoro: botella con mensaje, mapa de isla en isla, barco que cuenta los días, cavar en la X, izar la bandera.
  - `polaroid-aniversario/` — bodas de plata (25 años) como cámara instantánea: obturador, sacudir la foto para revelarla, cordel de polaroids, contador de exposiciones, dejar tu foto en el mural de corcho.
  - `cajita-bautizo/` — bautizo como caja musical: dar cuerda a la llave, la tapa se abre con melodía original y paloma que gira, cajoncitos con los detalles, pentagrama como cuenta regresiva, atar el lazo para confirmar.
- `tools/escenas/` — escenarios para reels de humor (chat de la tía, lista de mamá, notificaciones del grupo, expectativa vs realidad, llamada de la vecina, plano de mesas, rastreo “ya voy llegando”, encuestas ella vs él, marcador confirmados vs llegaron, calculadora del presupuesto, cámara de la portería, hoja “quién lleva qué”, galería de fotos, votación del 31, buscador del invitado, agüeros del 31, calendario de enero). Serie "Cosas que pasan en toda fiesta · parte N".
- `tools/` — scripts de grabación:
  - `record4.py <boda|novena|cumple>`: graba las invitaciones de `invitaciones/` (DPR=2 OUT_W=720 OUT_H=1280).
  - `record5.py <tia|mama|periodico|grado>`: graba las invitaciones nuevas y las escenas de humor (grado se acelera x2).
  - `record7.py <grupo|versus|vecina>`: serie de humor partes 1-3 (escenas nuevas).
  - `record8.py <mesas|llegando|novios|raspa|vinilo>`: serie de humor partes 4-6 + reels de raspa-fin-de-ano y vinilo-boda.
  - `record9.py <marcador|calculadora|camara|menu|raspa2>`: serie de humor partes 7-9 + reels de menu-empresa y raspa v2.
  - `record10.py <hoja|galeria|votacion|nochebuena|calendario|tarot|tesoro>`: serie de humor partes 10-12 + reels de nochebuena, calendario-boda-2027, tarot-30 y mapa-tesoro. `FAKE_NOW=<fecha ISO>` adelanta el reloj de la página para que la cuenta regresiva muestre lo del día de publicación.
  - `record11.py <buscador|agueros|enero|polaroid|cajita>`: serie de humor partes 13-15 + reels de polaroid-aniversario y cajita-bautizo (en `reels/pendientes/`).
  - `record12.py entrega` (con `BPM=<bpm de la pista>`): reels tipo JUEGO/RETO; la partitura se calcula con el BPM para que cada sobre caiga en un golpe.
  - `navidad_music.py <salida.wav> [seg] [variante]`: música navideña original sintetizada (cada variante suena distinta).
  - `reels/pendientes/`: reels ya listos que aún no se han publicado (se publican la semana siguiente y se mueven a `reels/AAAA-MM-DD-tema.mp4`).
  - `record.py` / `record2.py`: graban una invitación web en vertical con Playwright (Chrome headless),
    con textos en pantalla y registro de eventos (toques, sello, textos) para sincronizar efectos.
    Variables: `DPR=2 OUT_W=720 OUT_H=1280 TAG=<nombre>`; Chrome con `--force-device-scale-factor`.
  - `encode.py <tag>`: arma el MP4 (usar `OUT_W=1080 OUT_H=1920`).
  - `mix.py <tag> <musica> <volumen> [offset]`: mezcla música + efectos sintetizados. `SFX=magia|burbujas|despegue|suave|retro|papel|notif|llamada|raspa|vinilo|estadio|caja|teclado|camara|concurso|polvora` elige el juego de efectos.
  - `musica.py` / `pista.sh <estilo> <semilla> <seg> <salida.wav>`: genera música original (tropical, lofi, dembow, infantil, synthwave, romantico, house, chiptune), normalizada.
  - `carrusel.py <nombre> <carpeta>`: carruseles 1080×1350 (plantillas step, frase, bars, tipo, theme, noches, close_q).
  - Los scripts asumen rutas en /home/claude/reels: copiar `tools/*` allí y la música a `/home/claude/reels/audio/` (convertir mp3 a wav).

## Reglas de contenido
- Nunca mostrar datos reales de clientes: en las grabaciones se reemplazan nombre, dirección y teléfono por datos de ejemplo.
- Invitación demo de XV: https://ajcnazar.github.io/invitacion-flor/ — NO usarla más salvo que Alberto lo pida: ya se publicó demasiado contenido de XV.
- Variar eventos: bodas, cumpleaños infantiles y de adultos, baby shower, grados, diciembre (novenas, fin de año), aniversarios. Crear invitaciones nuevas en `invitaciones/` en vez de repetir las mismas.
- Cierre de cada caption: "Comenta INFO" + "Síguenos: cada día un diseño nuevo".
