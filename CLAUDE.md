# Steward: guía para Claude Code

Steward (antes se llamaba Comisario) es una app Lua para Assetto Corsa con Custom Shaders Patch (CSP). Hace de comisario de carrera: límites de pista, contactos, puntos de incidente, banderas, largadas parada y lanzada, y sanciones reales para el piloto y para la IA, offline y online. El autor es Matías.

Antes de empezar, lee también `TRASPASO.md`: estado actual, decisiones del reglamento que pidió Matías, pendientes y trampas conocidas.

## Cómo trabajar con Matías

- Escríbele en español de Chile, claro y directo. No tiene experiencia programando: cuando tenga que hacer algo él (instalar, probar en el juego, subir una versión), dale pasos numerados, en el orden en que los va a hacer, sin dar nada por sabido.
- Si no estás seguro de algo (una función de CSP, una ruta en su PC, un dato), dilo en vez de suponer.
- Si su idea tiene un problema, díselo directo antes de programarla.
- Las notas de versión para GitHub las prefiere en texto plano, sin Markdown.
- Cada vez que cambie `servidor/comisario_servidor.lua`, recuérdale que tiene que pegar el archivo nuevo en el gist, y pásale siempre estos dos links:
  - Editar: https://gist.github.com/matipriv768-blip/3d8548a91410b553ecd85a07440cbccf/edit
  - Ver: https://gist.github.com/matipriv768-blip/3d8548a91410b553ecd85a07440cbccf

## Estructura

| Ruta | Qué es |
| - | - |
| `apps/lua/Steward/Steward.lua` | Toda la app (unas 5.000 líneas, en secciones numeradas). |
| `apps/lua/Steward/manifest.ini` | Ventanas de la app y versión. |
| `apps/lua/Steward/img/` | Íconos claros en 48, 80 y 160 px; `img/oscuro/` son los del estilo oscuro e `img/resistencia/` los del estilo Resistencia (se generan con `arte/iconos_resistencia.py` a partir de las imágenes con fondo magenta de `arte/iconos_resistencia/`). |
| `apps/lua/Steward/fonts/` | Fraunces, Inter, Geist Mono, Saira y Barlow Condensed cursiva (licencia OFL), que la app carga con DWrite. Saira está reducida a letras latinas y fijada en tres cortes (normal, seminegrita y ancha negrita) a partir de la fuente variable de Google Fonts. |
| `apps/lua/Comisario/` | Aviso vacío que reemplaza la app vieja de quien venía de Comisario. Su `Comisario.lua` empieza con `-- STEWARD_STUB`; no borres esa marca, la app la usa para saber que no es la versión vieja. |
| `servidor/comisario_servidor.lua` | Script online del servidor (versión 1.15). El servidor lo carga desde el gist. |
| `test/` | Simulador de la API de CSP (`harness.lua`) y las pruebas. |
| `arte/` | Generadores de íconos y logo. |
| `web/` y `docs/` | El sitio web. `docs/` es lo que publica GitHub Pages; se genera con `web/`. |
| `herramientas/empaquetar.py` | Arma el zip de una versión. |
| `video/` | Video de presentación hecho con Remotion (ver `video/README.md`). Los textos están en `video/src/guion.ts`. |

## Pruebas (córrelas siempre antes de un commit)

Se necesita Python 3 y `pip install lupa`.

```
python3 test/check_i18n.py apps/lua/Steward/Steward.lua
python3 test/run_tests.py apps/lua/Steward/Steward.lua
python3 test/run_online.py apps/lua/Steward/Steward.lua
python3 test/run_server.py servidor/comisario_servidor.lua
```

En la versión 2.4.0 dan: 526 traducciones sin problemas, 229/229, 22/22 y 42/42. GitHub Actions corre lo mismo en cada push (`.github/workflows/pruebas.yml`). Si agregas o cambias una regla, agrega una prueba que falle sin tu cambio.

Para revisar el diseño sin abrir el juego:

- `python3 test/preview_settings.py salida.png es` dibuja la ventana de ajustes (`en` para inglés).
- `python3 test/preview_steward.py salida.png es cristal` dibuja los indicadores (`resistencia`, `medianoche`, `claro` o `sinfondo` para los otros estilos).

## Reglas del código

- Usa solo funciones de CSP verificadas en el SDK oficial (`acc-lua-sdk`). Las dudosas van dentro de `pcall`.
- Lua admite 200 variables locales por archivo y la app está cerca del tope. Lo nuevo va dentro de una tabla existente (`W` para los ajustes, `HX` para los indicadores, `RS` para cosas de Steward).
- Los textos que ve el piloto se escriben en español dentro de `tr('...')`, y la traducción va en la tabla `EN` al final del archivo, con los mismos huecos (`%s`, `%d`) en el mismo orden. El mensaje grande del juego no admite tildes: pasa por `plain()`. Los avisos al piloto se redactan como comunicados de dirección de carrera: impersonales, cortos y con el dato concreto ("Auto fuera de los límites de pista. Quedan 2 avisos"); las órdenes van en imperativo ("Cede la posición a...").
- Los ajustes nuevos van en `DEFAULTS` con un valor que no cambie el comportamiento anterior. Si son parte del reglamento, también van en `RULE_KEYS`, y hay que subir el número de la clave `comisario:reglas:N` (hoy es 8), porque cambia el formato del mensaje online.
- Las claves online siguen llamándose `comisario:*` a propósito, para no romper la compatibilidad con el script del servidor ni con versiones anteriores. No las renombres.
- Los mensajes online viajan escondidos por el chat del servidor (`ac.OnlineEvent`): menos de 175 bytes y al menos 200 ms entre uno y otro. La app los manda de a uno cada 0,6 s desde `net.outbox` (tope 12). Estado, reglamento y orden de bandera (`state`, `rules`, `ctl`) no se repiten en la fila; si se llena se descarta el aviso (`note`) más antiguo, y `ctl` sale primero (desde la 2.3).
- Los indicadores tienen cinco estilos (`hudTheme`: 0 sin fondo, 1 claro, 2 Medianoche, 3 Cristal, 4 Resistencia, el de fábrica desde la 2.3) con sus colores en `HX.PAL`. Resistencia imita las transmisiones de carreras de resistencia (bloques negros con rojo, de esquinas rectas con el borde derecho inclinado, títulos en mayúsculas en Barlow Condensed cursiva: `HX.F.endu`; la carpeta solo trae las cursivas, por eso se piden solo por peso); no uses logos ni nombres de campeonatos reales. `HX.dark` agrupa Medianoche, Cristal y Resistencia (pozo del icono, rombo de la marca, íconos oscuros). En claro los títulos van en Fraunces; en Medianoche, títulos en Inter y números y etiquetas en Geist Mono; en Cristal, Saira, con la ancha negrita para títulos y números (`HX.font`, `HX.F.race`). La letra oficial de la F1 es privada: no la agregues al repo. Las barras con relleno pasan por `HX.fill` (franjas en Cristal). Los colores de las ventanas salen de `RS.tint()`. Siempre en tipo oración (`HX.sentence`).
- Cada indicador se acomoda por separado (`FIXED_ORDER`: Status, Start, Msg, Pen). Sus ajustes son `hud<Clave>X`, `Y`, `S` (tamaño) y `On`; `hudFree` elige entre columna y libre. Para dibujar con el tamaño propio se usa `HX.es` dentro de `hs()`. El mapa para arrastrarlos está en `W.layoutMap`.
- `RS` se declara arriba del archivo (junto a `RP`), así que se puede usar desde cualquier sección.
- Los ajustes de quien venía de Comisario se copian una sola vez desde `Comisario.ini` (`RS.migrate`).
- Desde la 2.3, todo lo que pasa por `announce()` y `note()` también va al informe de la sesión (`RS.repAdd`, `RS.repWrite`), solo en carrera y clasificación y si `writeLog` está activo. La carpeta `steward_informes` se crea con `io.createDir` dentro de `pcall`; si falla, el informe va junto al registro. Esa función no está confirmada en el juego: revisa en el registro o en la carpeta si se creó.
- El primer error interno de cada sesión se avisa en pantalla (`RS.errWarned`).
- Para revisar en una prueba algo interno de la app (como la fila de mensajes), `test/run_online.py` tiene `find_internals`, que lo busca con `debug.getupvalue`. La app no expone nada para las pruebas.
- No copies código de otros plugins.

## Publicar una versión

1. Sube la versión en `Steward.lua` (`local VERSION`) y en `manifest.ini`, y escribe la entrada en `CHANGELOG.md`.
2. Corre las cuatro pruebas.
3. `python3 herramientas/empaquetar.py` crea `Steward-<versión>.zip` (el zip no se sube al repo; está en `.gitignore`).
4. En GitHub, Releases > Draft a new release, tag `v<versión>`, adjuntar el zip y pegar la descripción en texto plano.

## Sitio web

`python3 web/construir_web.py docs` regenera `docs/index.html` a partir de `web/textos.py` (español e inglés) y `web/ilustraciones.py`. Las fotos están en `docs/assets/fotos` y los scripts que las preparan en `web/fotos/`. GitHub Pages publica `main` / `docs` en https://matipriv768-blip.github.io/Steward/.

## Video

El video de presentación vive en `video/` y se hace con Remotion (React). Para cambiar textos o tiempos se edita `video/src/guion.ts`; para ver los cambios, `npm run dev` dentro de `video/`, y para el MP4, `npm run render`. Si cambia el aspecto de los indicadores en la app, regenera las imágenes con `python3 video/generar_hud.py` desde la raíz. Las fotos son generadas con IA: no muestran carreras reales.

## Probar en el juego

La app se instala copiando la carpeta `apps/lua/Steward` dentro de la carpeta de Assetto Corsa (en Steam suele ser `steamapps/common/assettocorsa`, pero confirma la ruta en el PC de Matías antes de copiar). El registro queda en `Documentos/Assetto Corsa/logs/steward_log.txt`; pídeselo cuando algo falle en el juego.
