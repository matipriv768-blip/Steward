# Cambios

## 2.4.0 — Estilo Resistencia
Junta la 2.3.0 de estabilidad con el estilo nuevo. No cambia ninguna regla.
- Estilo nuevo **Resistencia**, de fábrica: indicadores al estilo de las transmisiones de carreras de resistencia. Bloques negros de esquinas rectas con el borde derecho inclinado, una línea roja arriba, una franja del color del aviso a la izquierda y títulos en mayúsculas con letra angosta e inclinada (Barlow Condensed cursiva, licencia OFL, viene dentro de la app; la letra oficial del campeonato es privada).
- Las ventanas (Steward, clasificación y ajustes) y el mapa para acomodar los indicadores pasan a negro y rojo con este estilo.
- Cristal, Medianoche, Claro y Sin fondo siguen disponibles en Pantalla > Estilo. Al actualizar, todos pasan una vez a Resistencia.
- Avisos y sanciones redactados como comunicados de dirección de carrera, en español e inglés: "Auto fuera de los límites de pista. Quedan 2 avisos", "Cede la posición a Piloto en 20 s", "Exceso de velocidad en pits: 90 km/h (límite 82)", "Mantén la posición. Máximo 100 km/h". En práctica, la barra dice "SIN SANCIONES".
- Íconos nuevos para el estilo Resistencia: banderas planas e inclinadas y sanciones con símbolos simples, cada uno dentro de su bloque negro con la línea roja. Los demás estilos conservan sus íconos.
- La ventana de clasificación pasa a ser una torre de tiempos: bloque con la posición, piloto, incidentes, sanción y diferencia, con tu fila destacada y los colores del estilo elegido.
- Al terminar la carrera aparece una tarjeta de resultado con los tres primeros (con las sanciones ya aplicadas) y tu resumen: posición, sanción total, incidentes y mejor vuelta. Se va sola a los 30 segundos y se puede apagar en Pantalla > Otros.
- Descalificado offline: si la pista no deja que la app controle el auto, el aviso ya no dice "Auto retenido en pits" sino "Regresa a pits. Tus vueltas ya no cuentan". En la clasificación el descalificado queda último y no puede ganar, igual que antes.
- Una sola palabra para la partida: "largada" (largada lanzada, parada, corta y en falso) en la app, los ajustes, el script del servidor y los documentos. "Salida" queda solo para las salidas de pista.
- Script del servidor 1.15: mismos cambios de texto ("LARGADA LANZADA", "Mantén la posición hasta la bandera verde"). Las reglas no cambian. Hay que pegarlo de nuevo en el gist.
- Corregido: en el mapa para acomodar los indicadores y en los avisos con nombres de pilotos, las letras con tilde quedaban en minúscula ("SANCIóN").
- La barra de estado dice "INCIDENTES 0x / 17" en vez de "INC 0x / 17".
- En Sanciones, los deslizadores de puntos de incidente muestran "Nunca" cuando están en 0.
- Textos de los ajustes más claros: "A más velocidad, sanción más dura" (antes "Sanción según la velocidad"), "Mostrar indicadores de ejemplo para acomodarlos" y los botones de prueba "Levantar el pie".
- El LEEME del zip y el sitio web ya no nombran una versión vieja del archivo.
- Las vistas previas de prueba funcionan también en Windows.
- Incluye todo lo de la 2.3.0: la orden de bandera online que no se pierde, el informe de la sesión y el aviso de error interno.

## 2.3.0 — Más estable
Versión de estabilidad: no cambia ninguna regla ni el script del servidor (sigue en 1.14).
- Online, la orden de bandera del director (amarilla total, roja, verde) ya no se puede perder. Los mensajes entre apps salen de a uno cada 0,6 s desde una fila de 12. Antes, si una montonera llenaba la fila de avisos, se borraba el mensaje más antiguo aunque fuera la bandera roja, que recién se repetía 5 s después. Ahora se descarta el aviso más antiguo, nunca una orden de bandera, el reglamento ni el estado, y la orden de bandera sale antes que todo lo que espera.
- Informe de la sesión: en cada carrera y clasificación queda un archivo de texto en `Documentos\Assetto Corsa\logs\steward_informes`, con el resumen por piloto (puntos, salidas, contactos, sanciones, cumplidas y tiempo), el orden o el resultado corregido y todos los avisos. Se rehace cada pocos segundos, así que queda aunque se cierre el juego. Se apaga junto con el registro (Más > Guardar registro e informes en archivo).
- Si la app tiene un error interno, ahora lo avisa una vez en pantalla ("STEWARD: ERROR INTERNO"). Antes solo se veía en la ventana Steward y en el registro, y algunas reglas podían quedar sin revisarse sin que el piloto lo supiera.
- Documentación: el README dice qué se probó en el juego en noviembre de 2026 y qué no, y que online cada app juzga solo a su propio auto.

## 2.2.0 — Estilo Cristal
- Estilo nuevo **Cristal**, de fábrica: tarjetas de vidrio oscuro translúcidas con esquinas bien redondeadas, un brillo rojo F1 que baja desde arriba como vidrio iluminado, borde fino rojizo, letra Saira (cuadrada y ancha, al estilo de las transmisiones y juegos de F1; la letra oficial de la F1 es privada y no se puede incluir), el rombo de la marca en rojo y barras de progreso con franjas diagonales.
- Las ventanas (Steward, clasificación y ajustes) y el mapa para acomodar los indicadores toman los colores del estilo: rojo con Cristal, coral con los demás.
- Medianoche, Claro y Sin fondo siguen disponibles en Pantalla > Estilo. Al actualizar, todos pasan una vez a Cristal.
- Sin cambios en las reglas ni en el script del servidor (sigue en 1.14).

## 2.1.0 — Medianoche e indicadores a tu gusto
- Corregido: pasar por un piano grueso con un auto bajo y duro (por ejemplo un F1 2006) marcaba "golpe contra el muro". El salto vertical del auto se sumaba como si fuera un golpe. Ahora solo cuenta la velocidad horizontal, el auto tiene que terminar más lento de lo que entró y, si alguna rueda va sobre un piano, se exige un tirón mayor. Lo descartado queda anotado en el registro, con lo que habría medido la versión anterior. Probado en Spa con los F1 2006 de la IA: tres pisadas de piano que antes contaban como muro (15 a 19 km/h por el salto) ahora se descartan.
- Cada indicador (estado, largada, aviso y sanción) se acomoda por separado en Pantalla > Acomodar los indicadores: en columna como antes, o libre, cada uno en su lugar. Un mapa de la pantalla permite arrastrarlos con el mouse y en el juego se mueven al mismo tiempo. Cada uno se puede ocultar y tiene su propio tamaño.
- Estilo nuevo **Medianoche**, de fábrica: tarjetas casi negras con borde de un pixel y brillo arriba, títulos en Inter, números y etiquetas en letra monoespaciada (Geist Mono, licencia OFL, viene dentro de la app), íconos en un recuadro oscuro y un rombo coral como marca. Reemplaza al estilo oscuro; claro y sin fondo siguen disponibles.
- Las tres ventanas (Steward, clasificación y ajustes) usan los colores de Medianoche: grises casi negros y coral en lo elegido.
- Al actualizar, todos pasan una vez al estilo Medianoche.
- Ventana Steward: si los botones Amarilla total, Roja y Verde no caben al lado del nombre de la bandera, bajan a la línea siguiente (antes Verde quedaba cortado).
- Sin cambios en el script del servidor (sigue en 1.14).

## 2.0.0 — Comisario pasa a llamarse Steward
- Nombre nuevo: **Steward**. La app ahora vive en `apps/lua/Steward`. El zip trae una carpeta `Comisario` vacía que reemplaza a la anterior, para que no queden dos apps sancionando a la vez; esa carpeta se puede borrar.
- La primera vez, Steward copia los ajustes guardados de Comisario (reglamento, clave de administrador, lugar y tamaño de los indicadores).
- Si la app anterior siguiera instalada completa, Steward lo avisa en pantalla y en el registro.
- Interfaz rediseñada con estilo editorial: tarjetas con borde fino, títulos en letra serif (Fraunces) y textos en Inter. Las letras vienen dentro de la app.
- Tres estilos en Pantalla > Estilo: **claro** (de fábrica), **oscuro** y **sin fondo** (como el de la 1.x). La barra de estado es una píldora; la franja de color pasa a ser una línea fina.
- Íconos nuevos de banderas y sanciones, en dos juegos: trazo oscuro para el estilo claro y trazo claro para el oscuro.
- Logo e ícono de ventana nuevos. La ventana de ajustes usa los colores de la marca en pestañas, casillas y barras.
- El registro ahora se guarda en `Documentos\Assetto Corsa\logs\steward_log.txt`.
- Sitio web nuevo en español e inglés: https://matipriv768-blip.github.io/Steward/
- Script del servidor 1.14: solo cambia el nombre en sus mensajes. Es compatible con Comisario 1.6 y con Steward 2.0.
- Sin cambios en las reglas, las sanciones ni las largadas.

## 1.6.4
- Íconos nuevos con estilo de señal real de pista: banderas de tela en su asta (verde, amarilla, amarilla total con dos banderas cruzadas, roja, azul, blanca, a cuadros, negra y la blanca y negra de aviso) y placas de comisario para las sanciones (DT, SG, tiempo, levantar el pie, devolver la posición, descalificado y sanción cumplida).
- Logo e ícono de la ventana nuevos, hechos en SVG igual que los íconos (ya no con Canva).
- README: imagen de los indicadores actualizada y lámina con todas las banderas y sanciones.
- Sin cambios en las reglas ni en la largada.

## 1.6.3
- Offline, las sanciones propias del juego por cortar pista se apagan mientras el Comisario está activo, para que no se sumen a las de la app. Al apagar el Comisario o cerrar la app vuelven a como estaban. El registro dice si el juego lo permitió; si no, hay que desmarcarlas en Content Manager. Online no se tocan: las fija el servidor.

## 1.6.2
- Corregido: el espacio a cada lado de la línea de la IA se usaba al revés. Por eso en Monza el segundo de cada fila partía en el pasto, en Spa la fila quedaba sobre el piano y el radar a veces mandaba al carril equivocado.
- Al armar la fila en la cuenta regresiva, la app revisa si algún auto quedó con ruedas fuera de la pista. Si hay alguno, prueba el otro orden y se queda con el que deja menos autos fuera. Queda anotado en el registro.
- Radar: tu carril se mide desde el centro de la pareja (donde se separan las dos columnas), no desde el centro de la pista.
- Script del servidor 1.13: la misma corrección del lado para la fila online.

## 1.6.1
- Radar de la formación en fila doble: muestra tu carril (izquierdo o derecho, el contrario al del auto que larga en tu fila) y dónde vas sobre la pista. Si te pasas a la otra mitad, avisa "PÁSATE A LA IZQUIERDA" o "PÁSATE A LA DERECHA".
- La IA no se puede obligar a mantener su carril: el juego la lleva por su línea, así que en la formación tiende a ponerse en fila.

## 1.6.0
- Radar de la formación: debajo del velocímetro, la distancia al auto que tienes que seguir (el de adelante en tu columna o, si eres el segundo de una fila doble, el que va a tu lado), con una barra y un aviso: BIEN, ACÉRCATE, ABRE ESPACIO o TE ADELANTASTE. La distancia buena es la que tenías al quedar en la fila, así sirve offline y online. Se apaga en Largada > Radar de distancia.
- Pelotón más compacto offline: el líder de la IA sube de velocidad de a poco y afloja si la fila se estira, para que todos lleguen juntos a la verde.
- Formación más corta: el tramo recto para armar la fila se busca hasta 400 m más atrás (antes 600 m).
- Script del servidor 1.12: la fila online se arma igual que offline (tramo recto, pareja cerca de la línea de la IA con el segundo 4 m detrás, nadie sobre el piano). Si no caben dos autos, va en una sola fila; todos los pilotos llegan a la misma decisión.

## 1.5.8
- Fila doble escalonada: el segundo de cada fila va 4 m detrás del primero, como en una grilla real. Con los dos exactamente lado a lado, la IA de la pole no arrancaba (visto dos veces en Spa) y frenaba a toda la fila.
- Si uno o pocos autos de la IA quedan detenidos en la formación, la app lleva solo esos a la línea de la IA, un par de metros más adelante, y deja al resto donde está. Rearmar toda la fila en una columna queda solo para cuando casi toda la IA está detenida.
- Adelantar en la formación a un auto que se salió de la pista ya no obliga a devolver el puesto.

## 1.5.7
- Salida corta offline: la fila se arma en un tramo recto. Si donde se eligió partir la pista es curva, el primero parte en el primer tramo recto más atrás (hasta 600 m más). En una curva la línea de la IA pasa por encima del piano y los autos quedaban sobre él (Spa, 500 m antes de la meta).
- El registro anota a cuántos metros de la meta parte el primero y cuánto dobla la pista en la zona de la fila.

## 1.5.6
- Salida corta offline: ningún auto parte sobre el piano. Si la línea de la IA va pegada a un borde (en Spa, a 0,5 m), la fila se corre hacia adentro lo justo para que los autos queden en la pista.
- Fila doble: la pareja puede alejarse hasta 5 m de la línea de la IA (en Spa la IA arrancó a 3 m y no a 8 m). La pole y los impares van del lado más cercano a esa línea, como en una largada real.
- La vigilancia de la formación revisa todos los autos de la IA, no solo el primero: si uno queda detenido mientras el de delante ya anda, se le despierta y, si sigue igual, se arma una sola fila.

## 1.5.5
- Fila doble offline: la pareja de cada fila ahora va pegada a la línea de la IA (1,9 m a cada lado) y no al centro de la pista. En la prueba en Spa los autos que quedaron lejos de esa línea no arrancaban, y los que quedaron cerca sí. Si la línea va pegada a un borde y la pareja no cabe cerca de ella, la fila se arma en una columna desde el principio, sin moverla a mitad de la formación.
- El registro anota el espacio que hay a cada lado de la línea de la IA donde se arma la fila.
- La vigilancia de la formación espera un poco más después de despertar a la IA antes de pasar a una sola fila.

## 1.5.4
- Corregido: offline, con la fila doble la IA podía quedarse detenida en la fila y el juego terminaba retirándola (visto en Spa). Ahora cada auto movido se "despierta" en el motor de física, y si a los pocos segundos de la formación la IA de adelante sigue sin moverse, la app la vuelve a despertar; si tampoco arranca, arma la fila en una sola columna, y como último recurso le quita el límite de velocidad. Todo queda anotado en el registro.
- La fila doble solo se arma donde caben dos autos lado a lado: si la pista es angosta en ese punto o al costado hay un muro o desnivel, toda la fila va en una columna (antes el segundo de cada fila quedaba a 6 m del de delante).
- Corregido: un auto retirado que el juego manda a pits podía hacer salir la bandera verde antes de tiempo.
- El script del servidor no cambia (sigue en 1.11).

## 1.5.3
- Salida lanzada corta en dos filas: 1 y 2 lado a lado, 3 y 4 en la fila siguiente, respetando el orden de la grilla. Offline se elige en la app (Largada > Dos filas); online lo hace el script del servidor 1.11 (opción `twoWide`, activada por defecto). La IA tiende a ponerse en una sola fila al avanzar.
- Corregido: con la bandera verde la IA que larga delante del jugador seguía limitada y lo obligaba a pasarla antes de la meta. Ahora queda libre con la verde; la de atrás sigue sin poder pasar al de delante hasta la meta.
- En la fila doble, quedar unos metros detrás del que larga al lado no cuenta como adelantamiento.
- Script del servidor 1.11: fila doble.

## 1.5.2
- Corregido: offline, con la bandera verde la IA de delante seguía limitada hasta cruzar la meta, y al acelerar quedabas obligado a pasarla (y a devolver el puesto). Ahora con la verde todos aceleran; cada auto de la IA sigue sin poder pasar al de delante hasta la meta, y el primero de la fila queda libre de inmediato.
- El registro anota si el juego deja mover los autos a la fila durante la cuenta regresiva. Si no lo deja, se espera a las luces sin dejar los controles bloqueados.

## 1.5.1
- Offline, salida corta: los autos van a la fila durante la cuenta regresiva, igual que online. Antes aparecían en la grilla y saltaban a la fila al apagarse las luces.
- Offline, formación: cada auto de la IA anda al ritmo del que tiene delante, así nadie adelanta antes de la largada. Si alguno se adelanta, frena hasta que el otro vuelva a quedar delante.
- Después de la bandera verde, cada auto de la IA queda libre recién al cruzar la meta (antes se soltaban todos a la vez, antes de la meta).
- Corregido: después de una salida corta saltaba la bandera azul al cruzar la meta. La azul ahora usa el avance medido por la app y no el contador de vueltas del juego.
- Corregido: al reiniciar la carrera desde el menú quedaban sanciones, puntos y banderas de la carrera anterior.

## 1.5.0
- Idioma: la app completa se puede usar en español o en inglés (ajustes, avisos, panel e indicadores). Se elige arriba de los ajustes.
- Ajustes nuevos: nombre corto a la izquierda y control a la derecha, explicación al pasar el mouse, lista desplegable para el tipo de sanción y resumen del reglamento en uso. Se muestran solo las opciones principales; "Mostrar todas las opciones" agrega el resto.
- Indicadores más nítidos: contorno propio del juego en vez de copias del texto, todo dibujado en píxeles enteros, íconos en tres tamaños y escala según el alto de la pantalla.
- La columna de indicadores baja al 22 % de la pantalla para no tapar el espejo virtual.
- Script del servidor 1.10: opción `language = 'en'` para sus mensajes.
- Para quien traduce: `test/check_i18n.py` revisa que no falte ninguna traducción.

## 1.4.1
- Corregido: un descalificado con un drive-through pendiente recibía el aviso "drive-through no válido" al quedar detenido en pits. Ahora las sanciones pendientes se borran al descalificar.
- Script del servidor 1.8: al entrar al servidor muestra qué versión está cargada, para comprobar que el enlace del gist entrega la última.
- Script del servidor 1.9: en la salida corta el auto va a la fila apenas carga la carrera, durante la cuenta regresiva, y espera las luces ahí con los controles bloqueados. Antes aparecía en la grilla y saltaba a la fila al apagarse las luces.

## 1.4.0
- Interfaz fija: los indicadores van en una columna en un lugar fijo de la pantalla, elegido en los ajustes, y ya no son ventanas que se mueven.
- Estilo sin fondo: solo el ícono y las letras, con contorno oscuro. El fondo se puede volver a activar.
- El semáforo verde dura 8 segundos.

## 1.3.1
- Corregido: en la salida corta el auto quedaba mirando en sentido contrario.
- Corregido: después de la bandera verde, el script volvía a llevar los autos a la fila una y otra vez.
- El lugar en la fila cuenta solo los autos conectados, no los cupos vacíos del servidor.
- Quien entra con la carrera en marcha no es llevado a la fila.
- El descalificado queda en pits con los controles del auto bloqueados.
- Script del servidor 1.7.

## 1.3.0
- Salida lanzada corta: al largar, los autos van en fila a la última parte de la pista en vez de dar la vuelta de formación completa.
- Indicador de largada: velocidad contra el límite durante la formación (y durante la amarilla total o la roja) y semáforo verde al largar.
- El descalificado es enviado a pits, y de nuevo cada vez que vuelva a salir.
- Script del servidor 1.6.

## 1.2.0
- Íconos nuevos para las ocho banderas y las ocho sanciones, y logo nuevo.
- El cartel de sanción pendiente muestra el ícono y qué hay que hacer.
- Opción para volver a las banderas simples dibujadas.

## 1.1.0
- Un solo reglamento por defecto, más suave: límites de pista y contactos se sancionan con tiempo en vez de drive-through. Se quitaron los reglamentos de partida.
- Aviso del ganador con las sanciones aplicadas.
- Descalificación efectiva: el descalificado queda limitado a 50 km/h (con el script del servidor, u offline con la pista autorizada).
- Administrador: `adminPass` en el servidor; solo quien tenga la clave fija reglamento, salida y banderas, y los demás no pueden cambiarlos ni apagar la app. `requireApp` limita a 60 km/h a quien entre sin la app.
- Script del servidor 1.5.

## 1.0.2
- Corregido: tocar fondo en una bajada frenando o doblando fuerte se contaba como golpe contra el muro. Ahora solo cuenta un cambio de velocidad imposible para los neumáticos (más de 6 g).
- Salida lanzada: la bandera verde sale 100 m antes de la meta (ajustable), para que el limitador ya esté suelto al cruzarla.
- Con el script del servidor, el tipo de salida (parada o lanzada) se elige en la app; `lockStart = 1` en el servidor lo bloquea.
- Script del servidor 1.4.

## 1.0.0
- Banderas: verde, amarilla (auto detenido o sin control adelante), azul, blanca, a cuadros y negra.
- Prohibido adelantar con bandera amarilla: devolver el puesto o sanción.
- Dirección de carrera: amarilla total y bandera roja, offline o decretadas por el director para todo el servidor.
- Script del servidor: corta el acelerador sobre la velocidad de la amarilla total y la roja.
- Publicado como código abierto con licencia MIT.

## 0.8.0
- Reglamento Real Penalty: atajo con ventaja, escala de sanciones por velocidad, plazo de 2 vueltas y regla de las últimas vueltas.
- Script del servidor 1.1: la velocidad de formación la fija la app; bandera verde sin retraso al cruzar la meta.

## 0.1 a 0.7 (betas)
- Límites de pista, velocidad en pits y salida en falso.
- Contactos graduados, culpa, puntos de incidente y sanciones a elección.
- La IA cumple en pista; corregido el falso golpe contra el muro al salir de la pista.
- Indicadores en pantalla; práctica solo cuenta y clasificación solo invalida la vuelta.
- Online entre apps, con director de carrera.
- Salida parada o lanzada, devolver la posición, stop and go, descalificación y máximo de puntos de incidente.
- Script del servidor que impone la salida lanzada; cronómetro para no contar dos veces la misma salida de pista.
