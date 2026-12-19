# Capacitación docente CDA · IEST Anáhuac

Cursos, talleres y webinars de capacitación docente del Centro de Desarrollo Académico (CDA) del IEST Anáhuac, reunidos en un solo repositorio para tenerlos en orden y publicarlos con GitHub Pages.

## Organización

```
capacitacion-docente-cda/
├── index.html                       Página de inicio con enlaces a cada material
├── cursos/
│   └── ia-examenes-rubricas/        Uso de la IA para la elaboración de exámenes y rúbricas
├── webinars/
│   └── reingenieria-aprendizaje/    Momentos de clase y estrategias andragógicas
│       ├── index.html               Presentación interactiva
│       ├── contenido.json           Contenido fuente para reconstruir la presentación
│       ├── assets/                  Personajes ya integrados
│       ├── imagenes/                Ilustraciones que genera Dot (pendientes)
│       ├── INDICACIONES-DOT.md      Qué imagen va en cada espacio y cómo colocarla
│       └── integrar_imagenes.py     Coloca las imágenes en la presentación
└── recursos/
    └── identidad-visual/            Lámina maestra y personajes CDA para generar imágenes
```

Cada curso o webinar vive en su propia carpeta y abre desde su `index.html`. Todas las rutas son relativas, así que funcionan igual en GitHub Pages que al abrir los archivos en la computadora.

## Materiales

| Material | Tipo | Carpeta | Estado |
|---|---|---|---|
| Uso de la IA para la elaboración de exámenes y rúbricas | Taller | `cursos/ia-examenes-rubricas/` | Completo · copia del repositorio `taller-ia-examenes-rubricas-cda` |
| Momentos de clase y estrategias andragógicas | Webinar | `webinars/reingenieria-aprendizaje/` | Faltan 13 ilustraciones de Dot |

## Cómo agregar un curso o webinar nuevo

1. Crea una carpeta en `cursos/` o `webinars/` con un nombre corto en minúsculas, sin acentos ni espacios (por ejemplo `cursos/canvas-speedgrader/`).
2. Pon la presentación como `index.html` dentro de esa carpeta, con sus imágenes en subcarpetas y rutas relativas.
3. Si faltan ilustraciones, agrega una carpeta `imagenes/` y un `INDICACIONES-DOT.md` como el del webinar.
4. Agrega una tarjeta en el `index.html` de la raíz y una fila en la tabla de este README.

## Quién hace qué

- **Duet:** arma las presentaciones, las sube aquí y deja listas las indicaciones para Dot.
- **Dot:** genera las ilustraciones siguiendo el `INDICACIONES-DOT.md` de cada carpeta, las guarda en su `imagenes/` y las coloca en la presentación con el script de esa carpeta.
- **Alejandro:** revisa y decide cuándo se publica con GitHub Pages.

## Publicación

GitHub Pages todavía no está activado. Cuando el material esté listo: Settings → Pages → *Deploy from a branch* → `main` / `(root)`. El archivo `.nojekyll` ya está incluido para que GitHub sirva los archivos tal cual.
