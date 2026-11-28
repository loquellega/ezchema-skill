---
name: ezchema
description: Genera proyectos de Ezchema (.json + enlace para abrirlo): diagrama de señal, planta, Previz y hojas desde el análisis de una obra, o colocación de proyectores en un cuarto con el lienzo en px para motion.
---

# Ezchema · proyectos desde una conversación

[Ezchema](https://github.com/loquellega/ezchema) es una app web libre (GPL-3.0) para diagramas de montaje y señal de proyectos multimedia escénicos: diagrama de señal, planta a escala, Previz 3D, hojas carta y lista técnica. Es de Héctor Cruz Juárez, de la colección Alchemy of Meaning (Alquimia del Significado). Se usa gratis en **https://hectorcruz.com.mx/app/esquema/**.

Esta skill convierte lo que se habló en la conversación en un proyecto que se abre en Ezchema con un clic. Entrega siempre dos cosas:

1. **El archivo** `<slug>.json` (Ezchema » **Abrir**).
2. **El enlace «Abrir en Ezchema»**: el proyecto va comprimido dentro del enlace (`#p=…`), no se guarda en ningún servidor y la otra persona puede editarlo y guardarlo con **Guardar**.

## Dos modos

| Modo | Cuándo | Cómo |
|---|---|---|
| **A · Borrador del dispositivo** | «Pásalo a Ezchema», «dame los generales en Ezchema», análisis de una obra, guion o concepto | Armar el JSON con `referencias/formato-proyecto.md` y validarlo |
| **B · Proyección en un espacio** | Medidas de un cuarto o muro + proyectores: «¿dónde los cuelgo?», «¿qué resolución le pido a motion?» | `scripts/proyeccion.py` con un `config.json` |

Si un pedido trae las dos cosas (obra + medidas del espacio), haz B para la planta y los proyectores y suma el resto del dispositivo como en A.

## Archivos de la skill

- `referencias/formato-proyecto.md`: **la especificación completa** (campos, catálogo de claves, plantillas por clase, acomodo en hojas, caracteres seguros). Léela antes de armar un JSON a mano; manda sobre este resumen.
- `scripts/proyeccion.py`: cálculo de proyección y proyecto completo (modo B). Escribe `.json`, `.md` (informe) y `.url.txt` (enlace).
- `scripts/validar.py`: valida cualquier proyecto. Corre siempre antes de entregar.
- `scripts/enlace.py`: crea el enlace «Abrir en Ezchema» de cualquier `.json`.
- `ejemplos/`: `ecos-del-agua-borrador.json` (modo A), `cuarto-esquina-config.json` y `cuarto-esquina.json` (modo B).

Si no hay ejecución de código, arma el JSON a mano con la referencia, revisa con la lista de «Validación» de la referencia y entrega solo el archivo (sin enlace); dilo.

## Modo A · Borrador del dispositivo

1. **Recoge** de la conversación: nombre, compañía, equipo creativo, foro, fechas y, del análisis, las necesidades visuales (superficies, proyecciones, pantallas, cámaras, interacción, luz, elenco).
2. **No preguntes antes de generar.** Lo que falte se marca (ver Honestidad) y se enlista al final.
3. **Traduce** el análisis a elementos con la tabla «Del análisis del texto a los elementos» de la referencia.
4. **Construye** el JSON con las plantillas completas de la referencia: dos hojas carta **verticales** (señal en `pg1` y planta en `pg2`), `"v": 4`.
5. **Valida**: `python3 scripts/validar.py <slug>.json` hasta que diga OK.
6. **Enlace**: `python3 scripts/enlace.py <slug>.json`.

Puntos que más se olvidan:
- Copia la plantilla **completa** de cada clase; Ezchema no completa campos de dibujo.
- Puertos: solo los que se usan; los cables apuntan al **índice** del puerto. `a` siempre `out`, `b` siempre `in`.
- Proyector: tarjeta `proj-*` en la señal + `beamer` en planta (`noList: true`), con los mismos `lm`, `trMin`, `trMax`. Pantallas: par `link` / `link3`.
- Más de 10 tarjetas en una hoja: `"fold": "c"` (compactas) en las secundarias; más de 16, además `"ns": 0.85`.
- Nota de título siempre: `# Nombre` + 2–4 viñetas. Escenas como viñetas `- Escena · imagen · recurso`.
- Nada de `hostId`, `versions` con contenido, `logo` con imagen ni `v3`.

## Modo B · Proyección en un espacio

1. Arma `config.json` (ver `ejemplos/cuarto-esquina-config.json` y la tabla de abajo).
2. `python3 scripts/proyeccion.py config.json <slug>`.
3. Lee los avisos del informe (no cabe, toca el piso, imagen más alta que el muro). Si la configuración pedida no funciona, propón la alternativa con números.
4. `python3 scripts/validar.py <slug>.json`.
5. Entrega el `.json`, el enlace de `<slug>.url.txt` y responde con: la recomendación en una frase, la colocación (distancia, posición desde la esquina, altura de lente e imagen), **el lienzo para motion** (px, proporción, dónde caen esquinas o blending) y qué supusiste.

Configuraciones: `esquina` (un proyector por muro, imágenes juntas en la esquina, sin blending) y `muro` (`n` proyectores lado a lado con `blend`). El proyecto sale con muros extruidos, proyectores apuntados a su muro (`aim`), lienzo de entrada (`cvg`, `cvo`, `blend`) y una hoja con el mapa de píxeles. En Ezchema, el inspector del proyector da además el **PNG plantilla** del lienzo.

| Dato | Si no lo dicen |
|---|---|
| Medidas: `cuarto.ancho`, `fondo`, `alto` (m) | Preguntar; sin medidas no hay cálculo |
| `configuracion` | `esquina` si hablan de la esquina; si no, `muro` |
| `proyector.res` | `[1920, 1080]` |
| `proyector.trMin` / `trMax` (throw del zoom más abierto / más cerrado) | Si solo hay uno, `trMax = trMin × 1.2`. Si dudan entre dos valores, el **mayor** (conservador), y dilo |
| `proyector.lm` | 3000 |
| `proyector.alturaLente` | alto − 0.2 m, colgado e invertido |
| `imagenArriba` | alto − 0.25 m |
| `holguraTrasera` | 0.5 m |
| `n`, `blend` (modo muro) | 2 y 0.15 |
| `fuente` | Media server. Ej.: `{"key":"pc","t":"tower","label":"Computadora con Isadora","modelo":"","salida":"DP"}` |
| `software` | Ninguno. Ej.: `["sw-isadora"]` |
| `conversor` | Ninguno. Ej.: `{"label":"Convertidor DP a HDMI","de":"DP","a":"HDMI"}` |
| `montaje` | Ninguno. `{"label":"Soporte de techo para proyector"}` agrega soportes y cables de seguridad |
| `corriente` | Ninguna. `{"label":"Multicontacto","notas":"…"}` agrega contactos para proyectores y fuente |
| `proyecto` | `nombre`, `compania`, `disenador`, `venue`, `fecha`, `version` |

Fórmulas (para explicar o calcular a mano): ancho = distancia / throw; alto = ancho × resY / resX; lux ≈ lúmenes / área; densidad = resX / ancho (px/m); lienzo en esquina = 2 × resX con la esquina en x = resX; con blending = n × resX − (n − 1) × traslape.

## Honestidad

- Lo que no sale de la conversación no se inventa: modelo `""`, `provee: "Por definir"`, `len: ""`, `venue: "Por definir"`.
- Datos estimados con criterio de diseño (lúmenes, throw, medidas): van en `notes` con `Por confirmar:`.
- Nunca nombres de personas que no aparezcan en la conversación. `disenador` solo si la persona lo dijo.

## Texto

Español de México (o el idioma de la conversación) y **solo caracteres seguros para el PDF**: nada de flechas (→), ≈, ≥, ✓ ni emoji; usa `·`, `–`, `»`, `×`, `°`. Acentos, ñ, ¿¡ y comillas tipográficas sí.

## Entrega

- `<slug>.json` (slug en minúsculas, sin acentos, con guiones) y el enlace como `[Abrir en Ezchema](…)`.
- Mensaje breve: qué lleva (equipos, superficies, cables, hojas), **por confirmar**, y qué avisará la revisión de Ezchema (cables sin largo o largos, imagen que no cubre, traslapes DMX).
- El enlace necesita Ezchema v0.44 o más nueva. Si mide más de ~8000 caracteres, recomienda mandar el `.json` en lugar del enlace.
- Para editar en equipo: cada persona abre el enlace o el archivo, edita y guarda con **Guardar**; no hay edición simultánea.
