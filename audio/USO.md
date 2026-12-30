# Registro de música y efectos por reel

Regla (pedida por Alberto): **cada reel lleva un sonido distinto**. No repetir la misma pista (estilo + semilla) ni usar el mismo estilo dos reels seguidos; alternar también el juego de efectos (`SFX=` en mix.py: magia, burbujas, despegue, suave, retro, papel, notif, llamada).
Generar pistas nuevas con `tools/pista.sh <estilo> <semilla> <segundos> <salida.wav>`.
Estilos de tools/musica.py: tropical (cumbia), lofi, dembow, infantil (ukelele), synthwave, romantico (guitarra), house, chiptune (8 bits).
Juegos de efectos de mix.py: magia, burbujas, despegue, suave, retro, papel, notif, llamada, raspa, vinilo, estadio (pito de árbitro), caja (teclas + caja registradora), teclado (teclas + campanita), camara (obturador), concurso (chicharra + timbre de acierto). Navideña: `tools/navidad_music.py <salida> [seg] [variante]` (la variante transpone, cambia tempo y orden de frases: usar un número nuevo cada vez; la 0 ya se usó el 20 nov).

| Reel | Música | Efectos |
|---|---|---|
| 2026-11-11-boda | vals.mp3 | magia |
| 2026-11-12-pov-xv | vals.mp3 | magia |
| 2026-11-13-tres-cosas | pop.mp3 | magia |
| 2026-11-14-cuenta-regresiva | pop.mp3 | magia |
| 2026-11-15-apertura | vals.mp3 | magia |
| 2026-11-16-lluvia-sobres | vals.mp3 | magia |
| 2026-11-18-antes-vs-ahora | pop.mp3 | magia |
| 2026-11-18-baby-shower | pop.mp3 | magia |
| 2026-11-19-boda-playa | vals.mp3 | magia |
| 2026-11-20-novena | navidad_music.py | magia |
| 2026-11-22-cumple-espacial-v2 | musica.py synthwave semilla 22 | despegue |
| 2026-11-23-tia-direccion | musica.py tropical semilla 23 | burbujas |
| 2026-11-25-periodico-40 | musica.py lofi semilla 25 | suave |
| 2026-11-26-pov-lista-mama | musica.py dembow semilla 26 | papel (nuevo: lápiz + sello) |
| 2026-11-28-grado-videojuego | musica.py chiptune semilla 28 (estilo nuevo) | retro (nuevo: blips 8 bits) |
| 2026-11-30-boda-playa-pov (reemplaza 2026-11-19, que Instagram no distribuyó) | musica.py romantico semilla 30 | despegue |
| 2026-12-02-novena-cada-noche (reemplaza 2026-11-20, que Instagram no distribuyó) | musica.py infantil semilla 31 | suave |
| 2026-12-01-grupo-familia (humor parte 1) | musica.py house semilla 41 (estilo nuevo) | notif (nuevo: ping + campanita + pop) |
| 2026-12-04-expectativa-realidad (humor parte 2) | musica.py tropical semilla 44 | burbujas |
| 2026-12-06-vecina-llamada (humor parte 3) | musica.py synthwave semilla 46 | llamada (nuevo: clic, timbre de teléfono) |
| 2026-12-07-puedo-llevar-a-alguien (humor parte 4) | musica.py dembow semilla 51 | burbujas |
| 2026-12-08-raspa-fin-de-ano | musica.py house semilla 52 | raspa (nuevo: raspado de moneda + campanita) |
| 2026-12-10-ya-voy-llegando (humor parte 5) | musica.py tropical semilla 53 | notif |
| 2026-12-11-vinilo-boda | musica.py lofi semilla 54 | vinilo (nuevo: clic suave + subida al poner el disco) |
| 2026-12-13-ella-vs-el (humor parte 6) | musica.py romantico semilla 55 | suave |
| 2026-12-15-confirmados-vs-llegaron (humor parte 7) | musica.py house semilla 61 | estadio (nuevo: pito de árbitro + pop) |
| 2026-12-16-cena-empresa-carta | musica.py lofi semilla 60 | papel |
| 2026-12-17-presupuesto-calculadora (humor parte 8) | musica.py chiptune semilla 62 | caja (nuevo: teclas + caja registradora) |
| 2026-12-18-raspa-fin-de-ano-v2 (reemplaza 2026-12-08, que Instagram no distribuyó: 0 vistas) | musica.py synthwave semilla 63 | raspa |
| 2026-12-20-tio-madrugador (humor parte 9) | musica.py tropical semilla 64 | suave |
| 2026-12-21-nochebuena-recetario | navidad_music.py variante 5 | papel |
| 2026-12-22-quien-lleva-que (humor parte 10) | musica.py dembow semilla 71 | teclado (nuevo) |
| 2026-12-23-calendario-boda-2027 | musica.py romantico semilla 72 | despegue |
| 2026-12-25-desconocido-fotos (humor parte 11) | musica.py house semilla 75 | camara (nuevo: obturador) |
| 2026-12-27-donde-es-el-31 (humor parte 12) | musica.py synthwave semilla 77 | concurso (nuevo: chicharra + timbre) |
| 2026-12-28-buscador-invitado (humor parte 13) | musica.py house semilla 91 | teclado |
| 2026-12-30-tarot-30 | musica.py lofi semilla 81 | suave |
| 2026-12-30-reto-entrega-con-la-cabeza (formato JUEGO, reto 1; reemplaza la versión con dedos, borrada) | musica.py synthwave semilla 121 (108 bpm, los sobres caen en cada golpe) | reto (nuevo: ping al entregar, ding de nivel, blip en cuenta y obstáculos) |
| 2026-12-31-agueros-del-31 (humor parte 14) | musica.py tropical semilla 92 | polvora (nuevo: cohete que sube y revienta) |
| 2027-01-02-mapa-tesoro | musica.py infantil semilla 82 | burbujas |
| 2027-01-03-enero-de-fiestas (humor parte 15) | musica.py dembow semilla 93 | caja |
| pendientes/polaroid-aniversario (para la semana del 4 ene) | musica.py romantico semilla 101 | camara |
| pendientes/cajita-bautizo (para la semana del 4 ene) | musica.py lofi semilla 102 | suave |

Ya muy usadas (evitar por ahora): vals.mp3, pop.mp3, juego de efectos "magia".
