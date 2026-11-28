<img src="icon-512.png" width="96" alt="Ezchema">

# Ezchema · skill para Claude

Skill para que Claude arme proyectos de **[Ezchema](https://github.com/loquellega/ezchema)**, el maquetador libre de diagramas de montaje y señal, plantas a escala y Previz 3D para proyectos multimedia escénicos.

Le cuentas a Claude la obra, el concepto o el espacio, y te entrega:

- **un archivo `.json`** que se abre en Ezchema con **Abrir**, y
- **un enlace «Abrir en Ezchema»** que abre el proyecto directo en el navegador, listo para editar. El proyecto va comprimido dentro del enlace: no se guarda en ningún servidor.

Ezchema se usa gratis en **https://hectorcruz.com.mx/app/ezchema/** (el enlace necesita la v0.44 o más nueva; la v0.45 copia enlaces con esta dirección).

## Qué sabe hacer

| Modo | Le pides | Te entrega |
|---|---|---|
| **Borrador del dispositivo** | «Pasa este análisis de la obra a Ezchema» | Diagrama de señal, planta, superficies, pantallas, cámaras, luces y figuras en hojas carta, con lo que falta marcado «por confirmar» |
| **Proyección en un espacio** | «Cuarto de 5 × 5 × 3.2 m, dos proyectores 1080p de throw 1.2 a una esquina» | Distancia y posición de cada proyector, tamaño de imagen, brillo, zona de sombra, **lienzo en px para motion graphics**, y el proyecto con muros extruidos y proyectores ya apuntados en la Previz |

Ejemplo listo para abrir (Ezchema v0.44+):
https://hectorcruz.com.mx/app/ezchema/?src=https://raw.githubusercontent.com/loquellega/ezchema-skill/main/ezchema/ejemplos/cuarto-esquina.json

## Instalación

1. Descarga **[`dist/ezchema-skill.zip`](dist/ezchema-skill.zip)** (contiene la carpeta `ezchema/`).
2. **En Claude (web o escritorio):** súbelo en la sección de Skills de la configuración. Para el modo de proyección, la ejecución de código debe estar activa.
3. **En Claude Code:** copia la carpeta `ezchema/` a `~/.claude/skills/` (o a `.claude/skills/` de tu proyecto).

Después basta con pedirlo: «pásalo a Ezchema», «arma el borrador en Ezchema», «¿dónde cuelgo los proyectores en este cuarto?».

## Contenido

```
ezchema/
  SKILL.md                      instrucciones de la skill
  referencias/formato-proyecto.md   especificación completa del formato .json
  scripts/proyeccion.py         cálculo de proyección + proyecto + enlace
  scripts/validar.py            validador de proyectos
  scripts/enlace.py             enlace «Abrir en Ezchema» para cualquier .json
  ejemplos/                     borrador de obra y cuarto de esquina
```

## Trabajar con otras personas

Manda el enlace o el `.json`. Quien lo recibe lo abre en Ezchema, edita y guarda con **Guardar** (o vuelve a copiar un enlace con el botón **Enlace**). Cada quien edita su copia; no hay edición simultánea.

Para adaptar la skill, haz un fork del repo, cambia `SKILL.md` o los scripts y vuelve a comprimir la carpeta `ezchema/`.

## Licencia

Software libre bajo la [GNU General Public License v3.0](LICENSE).

## Créditos

Diseño, investigación y desarrollo: Héctor Cruz Juárez — https://hectorcruz.com.mx
Colección Alchemy of Meaning (Alquimia del Significado).

---

## English

A skill for Claude that builds **[Ezchema](https://github.com/loquellega/ezchema)** projects (signal diagrams, scaled plans and 3D previz for multimedia performance). Describe the piece, the concept or the room, and Claude returns a `.json` file plus an **"Open in Ezchema"** link that opens the project in the browser, ready to edit; the project travels compressed inside the link and is never stored on a server.

Two modes: a **device draft** from a script or concept analysis, and **projection in a space** (projector placement, image size, brightness, shadow zone, input canvas in pixels for motion graphics, and a project with extruded walls and aimed projectors).

Install: download `dist/ezchema-skill.zip` and upload it in the Skills section of Claude's settings (code execution on for the projection mode), or copy `ezchema/` to `~/.claude/skills/` in Claude Code. Ezchema runs free at https://hectorcruz.com.mx/app/ezchema/ (links need v0.44+). Texts are in Mexican Spanish by default.

Free software under the GPL-3.0. Design, research and development: Héctor Cruz Juárez — https://hectorcruz.com.mx · Alchemy of Meaning collection.
