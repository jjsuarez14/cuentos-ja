# Cuentos de J.A. — contexto del proyecto (traspaso)

Webapp de cuentos para dormir para J.A. (3 años). Producción: https://cuentos-ja.vercel.app
Repo: github.com/jjsuarez14/cuentos-ja (público) → Vercel publica solo en cada push a `main` (~1 min).
Usuario: Jofre (papá). Responder siempre en español latinoamericano, tratamiento de "usted".

## Cómo funciona
- `cuentos/*.txt`: un archivo por bloque. Cabecera de cada cuento:
  `=== id | semana | dia | momento | tipo | titulo | tema | fuente`
  - semana: 1 = semana del lunes 21/09/2026. `0` = sin fecha (se asigna en `ajustes.json`).
  - dia: lun…dom · momento: siesta | noche · tipo: ja | clasico | original | en | spidey
  - Párrafos separados por línea en blanco. Bloque final opcional `@@ Para papá` (una nota por línea) → recuadro en el lector.
- `cuentos/ajustes.json`: asigna cuentos a fechas concretas (lo que desplaza va al banco).
- `cuentos/festivos.json`: festivos escolares (rangos `AAAA-MM-DD..AAAA-MM-DD`).
- `python3 scripts/build.py` → genera `public/cuentos.json` (cuentos + agenda por fecha + festivos + banco) y VALIDA: noche todos los días, siesta en fines de semana/festivos, sin repetidos, largos dentro de tolerancia. Si falla, no publicar.
- `public/index.html`: app (un solo archivo). Agenda por fecha, festivos marcados, modo nocturno, tamaño de letra, "leído" en localStorage (por teléfono), recuadro "Para papá".
- Publicar: `python3 scripts/build.py && git add -A && git commit && git push`. Probar en producción con Playwright (iPhone 14, Europe/Madrid, fijando fecha con `page.clock.setFixedTime`).

## Reglas editoriales (acordadas con Jofre)
- Largo: siesta 750 palabras, noche 1.200 (±10 %). Inglés ~400 (±15 %; en-01..05 eran ~350). Ojo: los borradores suelen quedar 15-30 % cortos; contar con el script y ampliar con escenas reales.
- Siesta SOLO sábados, domingos y festivos escolares de Valencia (desde 07/10/2026). Noche todos los días.
- Cuentos de vida diaria (Teo de protagonista; antes se llamaba Simón): solo en siesta, nunca de noche (no sobreexcitar). Objetivo ≤25 %.
- Noches: final lento y calmado, imágenes de sueño, cierre "Y colorín colorado…".
- Inglés: SOLO en la siesta de sábado y domingo (desde diciembre 2026; entre semana todo en español), ~400 palabras, historia narrada y fluida (poco diálogo), recuadro "Para papá" (vocabulario, pronunciación aproximada, consejo de lectura).
- Spidey: RETIRADO el 30/11/2026 (Jofre: activa al niño, no lo ayuda a dormir). No crear más cuentos de Spidey ni de superhéroes; no hay tipo `spidey` en la app. Fechas pasadas sin siesta listadas en `_sin_siesta` de ajustes.json.
- Temas prioritarios: compartir, portarse bien, "Todavía no puedo… ¡pero lo voy a intentar!" + "¿Me ayudas?" (no prohibir "no puedo": completar la frase). También: amigos nuevos, esperar turno, saber perder, miedos con enfoque de valentía (oscuridad, monstruos, perderse, tormentas, médico).
- NO: princesas, temas de niñas, LGBTQ/inclusión. Sí: deportes VARIADOS con mención libre (baloncesto sí, pero también fútbol, carreras, natación, trineo, bicicleta, tenis…; pedido de Jofre 10/12/2026: que el baloncesto no sea el único deporte), música, aventuras, clásicos de dominio público.
- Idioma: español LATINOAMERICANO (carro, lentes, cobija, durazno, media, papa, torta, colegio, manejar, estacionar, monopatín, enojarse, acostarse). Prohibido: vosotros, coger, vale, enfadar, tumbar, gafas, coche, manta, tarta, zumo, patata, tirita, pegatina, lobezno, cole.
- Sin meta-comentarios del autor dentro del texto ("perdón, quise decir…").

## Familia y personajes recurrentes
- J.A. (Joffre Alejandro, "Jota A"), 3 años, pelo rizado, ama el baloncesto (pelota naranja), la música, Disney, Spidey. Nació en Chile; padres venezolanos; viven en Valencia (España). Colegio a tiempo completo.
- Mamá y Papá · Abuela y Abuelo (en Venezuela; videollamadas los domingos; abuelo toca el cuatro, abuela hace arepas).
- Maestra Inés · amigos del colegio/parque: Sergio, Diego, Martín (llegó nuevo), Leo (empujaba; ya amigos), Pau (habla valenciano), Lucía, Marcos (mayor, máscara) · Eder (amigo de la familia, alto y chistoso).
- Frases/recursos ya usados con J.A.: "regla de la mano en alto" (¡Para! ¡No me gusta!), respirar "como oler una flor / soplar una vela", "Campeonato de Ordenar", "los buenos jugadores miran a todo el equipo".

## Estado al 10/12/2026
- Agenda completa hasta el domingo 31/01/2027. 184 cuentos. Banco vacío.
- DESPERSONALIZACIÓN (pedido de Jofre, 02/11): los nombres reales lo activan en vez de dormirlo. NUNCA usar J.A., Inés, Sergio, Diego, Martín, Leo, Pau, Lucía, Marcos ni Eder en los textos. Personajes ficticios: Teo (antes Simón; cambiado el 10/12/2026 a pedido de Jofre en todos los archivos; protagonista "vida diaria", tipo ja), maestra Rosa, Rodrigo, Joaquín, Gabriel, Óscar, Toni, Clara, Raúl, Félix. Mamá, Papá, Abuela y Abuelo se mantienen genéricos. En la app, el tipo ja se muestra como "Vida diaria".
- INGLÉS desde en-06: "historias" narradas en pasado, fluidas, poco diálogo, ~400 palabras (±15 %). en-01..en-05 siguen en el estilo antiguo (frases cortas y repetitivas): candidatas a reescribir.
- Noviembre: noches n-01..n-16 (noviembre1/2.txt), inglés en-06..en-13 (ingles2.txt), siestas sp-03..sp-06 y s-01, s-02 (noviembre3.txt), más las 7 piezas del banco.
- Diciembre (publicado): noches d-01..d-31 (diciembre1..15.txt), siestas en inglés en-14..en-21 (ingles3.txt, sábados y domingos), siestas en español ds-01..ds-09 (diciembre_siestas1..3.txt, festivos entre semana: 8/12 y 22-25, 28-31/12).
- Enero 2027 (publicado 10/12): noches e-01..e-31 (enero1..8.txt), siestas en inglés en-22..en-31 (ingles4/5.txt, sáb y dom), siestas en español es-01..es-04 (enero_siestas1.txt, festivos 1, 4, 5 y 6/1). Reyes: 5/1 noche de espera, 6/1 paje y trompo.
- EJE DE VALORES (pedido de Jofre, 10/12/2026; mantenerlo en las próximas tandas, dosificado, sin sermones, el protagonista aprende actuando): (1) competitividad: perder sin enojarse, ganar con humildad, felicitar; (2) compartir: nunca obligado, está bien no querer, compartir nace de uno; (3) decir que no y poner límites: «¡Para! Así no me gusta», alejarse y buscar a un adulto si no escuchan, aceptar cuando otros no quieren jugar y buscar otro juego; (4) educación: buenos días/tardes/noches, no interrumpir a los adultos (mano en el hombro y esperar), esperar turno, permiso, por favor, gracias; (5) paciencia y emociones: nombrar lo que se siente, respirar (flor/vela), contar hasta diez, «todavía no puedo… ¡pero lo voy a intentar!». En enero: competir 10, compartir 8, límites 6, educación 10, paciencia/emociones 11 (45 cuentos).
- Próximo: febrero 2027 (01/02 → 28/02). Revisar festivos escolares de febrero en festivos.json (no hay en la GVA salvo locales). Noche todos los días en español; siestas sáb/dom en inglés; seguir el eje de valores.
- Festivos pendientes de confirmar: días no lectivos de València ciudad (Fallas 15-18/03/2027 es propuesta).
- Libro impreso (fase posterior): 4 tomos de 14 cuentos, 8×10", 1 ilustración por cuento, KDP color estándar (~2,90 EUR/tomo). Excluir cuentos `imprimible: false`. Antes de maquetar: cerrar textos y aprobar un cuento de muestra.
- Fase 2 opcional: Supabase para compartir las marcas de "leído" entre los dos teléfonos.

## Títulos ya usados (no repetir)
- J.A.: el amigo que hablaba distinto · el campeonato de ordenar · el cumpleaños de Sergio · el día que Diego no quería jugar · el niño nuevo · el partido en el parque · el turno del tobogán · la fiesta de disfraces · la llamada de los abuelos · la paella del domingo · la regla de la mano en alto · la visita a la doctora
- Clásicos: Aladino · Alicia · El gato con botas · El gigante egoísta · El león y el ratón · El ratón de campo y el de ciudad · El ruiseñor del emperador · El sastrecillo valiente · El traje nuevo del emperador · Gulliver · Juan y las semillas mágicas · La cigarra y la hormiga · La liebre y la tortuga · Los duendes y el zapatero · Los músicos de Bremen · Los siete cabritillos · Los tres cerditos · Los tres chivitos · Mowgli y Baloo · Pinocho · Pulgarcito · Robin Hood · Robinson Crusoe · Simbad · Tío Tigre y Tío Conejo
- Originales: Bongo y su tambor · Coco el loro · El autobús de la noche · El balón que quería ver el mar · El barquito de papel · El cohete de cartón · El dragón que tenía miedo de la oscuridad · El faro · El oso que no podía dormir · El pingüino y el sol · El tren de los sueños · Hugo y el camión de la basura · La Luna que quería jugar al baloncesto · La cobija de los abrazos · La estrella que se cayó del cielo · La orquesta de los grillos · Nico el pulpo · Nilo y la luciérnaga · Pincho y las hojas de otoño · Pipo el canguro · Rulo y su trompeta · Tito el delfín y la tormenta · Tomi y el monstruo del armario
- Inglés: Little Bear Can Try · Max Shares His Bananas · Ten Little Stars · The Big Orange Ball · The Magic Words
- Spidey: el nuevo truco de Spin · el parque para todos · el robot de juguete · la carrera de telarañas · la gran pelota de Hulk · el día de lluvia
- Vida diaria (Teo): la torre que se caía · el día de traer un juguete
- Clásicos (nov.): La gallinita roja · Pedro y el lobo · Nils y el viaje con los gansos · Cómo le salió la trompa al elefante · Don Quijote y los gigantes del molino · La zorra y la cigüeña · El viento y el sol
- Originales (nov.): El robot que aprendió a decir gracias · La semilla que quería ser árbol · El castor que construyó la presa · La ballena que cantaba nanas · El erizo que aprendió a abrazar · El viaje de la gotita de lluvia · La ardilla que quería encestar · El jardinero de las estrellas · Rayo, el perro bombero
- Inglés (dic.): The Snowman's Red Hat · The Little Fox and the First Snow · The Penguin Who Shared His Scarf · The Star at the Top of the Tree · The Reindeer Who Arrived Late · The Gift in the Snow · The Sleepy Snowflake · The Bear Who Counted the Stars
- Noches (dic.): El primer copo de nieve · La bufanda roja de Nacho · El soldadito de plomo · Rodrigo y el muñeco de nieve · El patito feo · Los elfos del taller de juguetes · Nube, el reno y la noche larga · Las luces del pueblo de abajo · La zorra y las uvas · El cascanueces · El pino que quería ser árbol de Navidad · Ricitos de oro y los tres osos · Joaquín y el trineo grande · La paloma y la hormiga · La campana que no sonaba · El cartero de las nieves · Un cuento de Navidad · El hombrecito de jengibre · El pastorcito y el lobo · La nutria y el río helado · La noche más larga del año · La ratita presumida · El camello que llegó tarde · La Nochebuena en la granja · El regalo más bonito · La tortuga que quería ver la nieve · El gigante que dormía en la montaña · El mapa del tesoro de invierno · El cangrejo ermitaño que cambió de casa · La lucecita que quería brillar más · El año que se fue a dormir
- Siestas ES (dic.): Teo y el árbol de Navidad · El cuervo y la jarra · La cabra y las campanillas · Teo y las galletas de Nochebuena · El muñeco de nieve que quería ver la primavera · La sopa de piedra · La jirafa que no cabía en el trineo · Los dos amigos y el oso · El osito que quería quedarse despierto hasta las doce
- Inglés (nov.): The Elephant Who Shared the Water · The Little Train on the Big Hill · The Cat Who Lived in the Lighthouse · The Turtle Who Learned to Swim · The Bear's Long Winter Sleep · The Owl and the Stormy Night · The Garden of Kind Words · The Moon's Night Walk
- Noches (ene.): El reloj que no tenía prisa · Los dos gallos · El osito que perdió la carrera de trineos · Los dos hermanos y el trigo · Mateo y la noche de Reyes · El paje más pequeño de los Reyes · El patito que aprendió a decir «así no me gusta» · El búho que esperaba su turno · La gallina de los huevos de oro · El volcán que aprendió a respirar · Pompón y las palabras de la puerta · El partido del bosque nevado · El niño y la jarra de nueces · Tula, la tortuga que sabía cuidar su casa · El trencito de los buenos días · La nube gruñona · El roble y la caña · Bellota, la ardilla que guardaba su tesoro · Rufo, el zorro que siempre quería ganar · El caracol y el colibrí · Pancho y la mano en el hombro · El perrito que buscó otro juego · Las dos cabras en el puente · La torta para tres · El tigre que contaba hasta diez · Quiquiriquí a la hora justa · El leoncito que quería ser el primero en todo · Pío y el primer vuelo · El abrigo del espantapájaros · La carrera de los caracoles · El farolero de la calle larga
- Siestas ES (ene.): Teo y el juego de memoria · Teo y el juego que no le gustaba · Teo y la carta de Reyes · Benito y el trompo de Reyes
- Inglés (ene.): The Little Owl Who Waited His Turn · The Rabbit Who Lost the Race · The Squirrel's Shiny Acorn · The Puppy Who Said Stop · The Hedgehog Who Took a Deep Breath · The Duck Who Always Wanted to Be First · The Frog Who Knocked on the Door · The Seal Who Found Another Game · Two Kittens and One Ball of Wool · The Snail Who Was Never in a Hurry
