# Indicaciones para Dot · Webinar «Momentos de clase y estrategias andragógicas»

Dot: tu tarea en esta carpeta es **generar las 13 ilustraciones** de la tabla, guardarlas en `imagenes/` con el nombre exacto que se indica y **colocarlas en la presentación** con el script `integrar_imagenes.py`.

## Qué revisar antes de empezar

1. Abre la presentación (`index.html`) para ver dónde va cada imagen. Cada espacio pendiente aparece como un recuadro naranja punteado con su código (DOT-01 a DOT-13).
2. Usa como referencia de estilo los archivos de `../../recursos/identidad-visual/`:
   - `identidad-visual-induccion.png`: lámina maestra con paleta, trazo y personajes aprobados.
   - `profesora-cuerpo-completo-referencia.png`: apariencia de la profesora.
   - `profesor-planificacion.png` y `profesora-reflexion.png`: personajes ya aprobados con transparencia real.
   Adjunta la lámina maestra y el personaje correspondiente a tu herramienta de imágenes en cada generación; no recrees a los personajes solo con descripciones.

## Estilo común (todas las imágenes)

- Ilustración editorial plana de la colección CDA, la misma de la lámina maestra.
- Personajes: profesora de cabello largo ondulado castaño y aretes dorados; profesor con canas, barba y lentes; estudiantes universitarios jóvenes y diversos.
- Paleta: naranja #F95F28, azul #2458B8, morado #7445B9, verde #13857B, más neutros de la lámina.
- **Fondo transparente real** (PNG con canal alfa). Nada de fondo blanco ni cuadrícula de transparencia dibujada.
- Personajes de **cuerpo completo, sin cortes** de pies, manos ni cabeza, con un margen libre alrededor.
- **Sin texto** dentro de la imagen (ni títulos, ni etiquetas, ni frases en pizarrones o pantallas).
- No repitas la misma pose en imágenes de una misma diapositiva.

## Formato de entrega

- PNG con transparencia, mínimo **1600 px** en el lado más largo.
- La proporción de la tabla es la del espacio en la diapositiva; la imagen se ajusta sin recortarse, así que basta con acercarse a ella.
- Nombre de archivo exacto, en minúsculas salvo el código, sin espacios ni acentos.
- Guarda todo en `webinars/reingenieria-aprendizaje/imagenes/`.

## Las 13 imágenes

| Código | Diapositiva | Archivo | Proporción | Qué debe mostrar |
|---|---|---|---|---|
| DOT-01 | 1 · Portada | `imagenes/DOT-01-momentos-portada.png` | 4:3 horizontal | Grupo de docentes universitarios cruzando juntos un puente entre dos bloques, rodeados de hojas y notas. |
| DOT-02 | 5 · ¿A quién le enseñas? (andragogía) | `imagenes/DOT-02-andragogia-profesora-guia.png` | 2:1 horizontal | Profesora guiando a un grupo de estudiantes adultos que comparten ideas alrededor de una mesa. |
| DOT-03 | 5 · ¿A quién le enseñas? (heutagogía) | `imagenes/DOT-03-heutagogia-estudiante-autonomo.png` | 2:1 horizontal | Estudiante trabajando por su cuenta con laptop y libros; el profesor al fondo, disponible. |
| DOT-04 | 6 · Modelo SSDL (transmisor) | `imagenes/DOT-04-profesora-explicando-al-frente.png` | 5:4 | Profesora al frente explicando un esquema en el pizarrón. |
| DOT-05 | 6 · Modelo SSDL (motivador) | `imagenes/DOT-05-profesor-motivando-estudiante.png` | 5:4 | Profesor entusiasta animando a un estudiante. |
| DOT-06 | 6 · Modelo SSDL (facilitador) | `imagenes/DOT-06-profesora-facilitando-equipo.png` | 5:4 | Profesora sentada con un equipo, como una participante más. |
| DOT-07 | 6 · Modelo SSDL (delegador) | `imagenes/DOT-07-estudiante-trabajo-autonomo.png` | 5:4 | Estudiante trabajando con autonomía; el profesor observa al fondo. |
| DOT-08 | 9 · Tres momentos (inicio) | `imagenes/DOT-08-profesora-inicio-clase.png` | 3:2 horizontal | Profesora lanzando una pregunta intrigante al inicio de la clase. |
| DOT-09 | 9 · Tres momentos (desarrollo) | `imagenes/DOT-09-desarrollo-clase-equipos.png` | 3:2 horizontal | Estudiantes trabajando en equipos mientras el profesor orienta a uno. |
| DOT-10 | 9 · Tres momentos (cierre) | `imagenes/DOT-10-estudiante-reflexion-cierre.png` | 3:2 horizontal | Estudiante escribiendo una breve reflexión al final de la clase. |
| DOT-11 | 12 · Estrategias para abrir | `imagenes/DOT-11-profesor-pregunta-detonadora.png` | 2:1 horizontal | Profesor lanzando una pregunta al grupo; estudiantes responden en sus celulares. |
| DOT-12 | 13 · Estrategias para el desarrollo | `imagenes/DOT-12-profesora-junto-pantalla.png` | 3:2 horizontal | Profesora de cuerpo completo de pie junto a una pantalla, señalándola. |
| DOT-13 | 15 · Estrategias para cerrar | `imagenes/DOT-13-estrategias-cierre-semaforo.png` | 5:2 horizontal | Estudiantes en semicírculo levantando tarjetas verdes, amarillas y rojas. |

## Cómo colocarlas en la presentación

La presentación no tiene las diapositivas escritas como HTML suelto: todo el contenido vive dentro de `index.html` como datos (`const DECK={...}`), con las comillas escapadas (`\"`) y cada `<` escrito como `\u003c`. Por eso **no conviene editar `index.html` a mano**: una comilla mal escapada rompe toda la presentación. Para eso está el script.

1. Con las imágenes ya en `imagenes/`, entra a la carpeta y corre:

   ```
   cd webinars/reingenieria-aprendizaje
   python3 integrar_imagenes.py
   ```

   No necesita instalar nada. Por cada imagen que encuentre, cambia el recuadro punteado `DOT-NN` por la imagen, en `index.html` y en `contenido.json` a la vez.
2. Lee lo que imprime:
   - **Ya colocadas** y **Recuadros que siguen pendientes**: deben sumar los 13.
   - **Revisar:** aparece si una imagen no es PNG, no tiene transparencia o mide menos de 1600 px. Corrígela, vuelve a guardarla con el mismo nombre y corre el script otra vez.
3. Abre `index.html` en el navegador y recorre las diapositivas 1, 5, 6, 9, 12, 13 y 15: cada imagen debe verse completa, sin tapar texto y sin recuadro punteado.
4. Sube en un solo commit las imágenes, `index.html` y `contenido.json`, por ejemplo «Agrega e integra ilustraciones DOT-01 a DOT-13».

El script se puede correr las veces que haga falta: las imágenes ya colocadas se saltan y los espacios sin imagen se quedan como recuadro.

### Qué hace exactamente con cada espacio

Busca `<figure class="dot-slot" data-dot="DOT-NN" …>…</figure>` y lo cambia por:

```html
<figure class="dot-img" data-dot="DOT-NN" style="margin:0;width:(el mismo del recuadro);height:(el mismo del recuadro);display:flex;align-items:center;justify-content:center">
  <img src="imagenes/DOT-NN-….png" alt="(descripción en español)" style="max-width:100%;max-height:100%;width:auto;height:auto;object-fit:contain;display:block">
</figure>
```

Conserva el ancho y alto del recuadro, usa ruta relativa `imagenes/…` (funciona en GitHub Pages y al abrir el archivo en la computadora) y pone un texto alternativo en español para lectores de pantalla. Los textos alternativos están en la tabla `IMAGENES` al inicio del script.

### Qué no tocar

- Títulos, textos, colores, tipografía, orden de las diapositivas ni los botones de navegación.
- El personaje que ya está en la diapositiva 17 (va incrustado en el HTML).
- El motor de la presentación (el código fuera de `const DECK={...}`).
- Los nombres de archivo: si cambias uno, el script no encuentra la imagen.

Si una imagen se ve mal colocada (muy chica, cortada o encima del texto), no ajustes el HTML: deja la nota en `imagenes/NOTAS.md` y Duet la acomoda.

## Al terminar

Deja una nota en `imagenes/NOTAS.md` con la herramienta que usaste y cualquier imagen que hayas tenido que ajustar o que no quedó fiel al personaje. Si alguna no se pudo generar, indícalo ahí con su código; las demás se integran igual.
