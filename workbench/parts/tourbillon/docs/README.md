# Tourbillon

A cage that carries balance, lever and escape wheel round and round, so that no position lasts long enough to spoil the rate. The escape wheel's pinion rolls on a wheel that stands still, and that is what drives it. With a toothed cage for a carousel, and an outer cage that turns the whole thing about a second axis.

**Unmeasured.** No unit has been built from this cartridge. Nothing here is a claim about how well it keeps time.

| Mode | What it is |
| --- | --- |
| `cage_base` | Three pillars, an arm for the escapement and the pinion that turns it all |
| `cage_bridge` | Closes the cage from above |
| `escape_pinion` | Rolls round the fixed wheel |
| `fixed_wheel` | Screwed down on three feet; it never turns |
| `tourbillon_bridge` | Holds the cage's upper pivot |
| `carousel_base` | The same base with teeth round its rim |
| `outer_cage` | Turns the tourbillon about a second axis |
| `still_crown` | As the outer cage turns, the inner one rolls on it |

The frame: millimetres, +z toward the viewer, the balance's axis at the origin, the upper face of the fixed wheel a gap below z = 0, where the cage's base begins. The escape wheel's arbor lies toward -y, the lever's on the same line. The outer cage turns about an axis along x.

## How the parts go together

**Inside the cage** go the wheel, lever and roller of `lever-escapement` and a balance from `balance-and-spring` with a rim smaller than `escape_at`. The distances fit the wheel of 50 mm with a 36 mm fork at the defaults, and the one of 80 mm with a 56 mm fork in the large preset. The spring's stud sits on the cage bridge.

**How it runs.** The train turns the small pinion under the cage. The cage carries the escape pinion round the fixed wheel, which makes it roll, and the escapement lets it go on one tooth at a time. With 80 and 8 teeth and an escape wheel of fifteen, the cage goes round once in 300 beats: one minute at five beats a second.

**A flying tourbillon** leaves out the upper bridge and gives the lower axis a longer bearing.

**A carousel** is driven at its rim. Let the central wheel turn too, on a tube of its own, and the cage may go round as slowly as you like.

**A second axis.** Screw the feet of the fixed wheel to the outer cage and use the carousel base. The still crown is held from outside, through the bore of the upright; when the outer cage turns, the rim rolls on the crown and the inner cage goes round as well.

## Parameters

| Parameter | Default | Range | Meaning |
| --- | ---: | --- | --- |
| `escape_at` | 71.2 | 40–200 mm | To the escape wheel: from the balance's axis |
| `lever_at` | 42.3 | 20–150 mm | To the lever: from the balance's axis |
| `cage_height` | 34 | 14–100 mm | Inside height: between base and bridge |
| `fixed_teeth` | 80 | 48–120 | Fixed wheel: teeth |
| `leaves` | 8 | 6–12 | Escape pinion: leaves |
| `drive_leaves` | 14 | 10–24 | Cage pinion: leaves |
| `rim_teeth` | 132 | 80–200 | Carousel: teeth round its rim |
| `thickness` | 3 | 1.6–8 mm | Thickness: of plates and wheels |
| `gap` | 0.6 | 0.3–2 mm | Between levels: room between one part and the next |
| `post_dia` | 2 | 1.2–6 mm | Pivots: of balance, lever and escape wheel |
| `play` | 0.15 | 0.05–0.4 mm | Play: of all pivots |

## Reproduction

```sh
y4d-spec check ./tourbillon --render --require-openscad --parity --openscad-path libs --openscad-path .
```

`family.py` is the authored source; `main.py` is generated from it and from `commons-lib/hardware/` (`clock_teeth`, `clock_wheels`, `clock_drives`).

## En español

Una jaula que lleva dando vueltas al volante, al áncora y a la rueda de escape, para que ninguna posición dure lo bastante como para echar a perder la marcha. El piñón de la rueda de escape rueda sobre una rueda quieta, y eso es lo que lo mueve. Con una jaula dentada para un carrusel, y una jaula exterior que gira todo sobre un segundo eje.

**Sin medir.** No se ha construido ninguna unidad con este cartucho. Nada de lo que se dice aquí es una afirmación sobre su exactitud.

| Modo | Qué es |
| --- | --- |
| `cage_base` | Tres pilares, un brazo para el escape y el piñón que lo gira todo |
| `cage_bridge` | Cierra la jaula por arriba |
| `escape_pinion` | Rueda alrededor de la rueda fija |
| `fixed_wheel` | Atornillada en tres pies; nunca gira |
| `tourbillon_bridge` | Sostiene el pivote superior de la jaula |
| `carousel_base` | La misma base con dientes en la orilla |
| `outer_cage` | Gira el torbellino sobre un segundo eje |
| `still_crown` | Al girar la jaula exterior, la interior rueda en ella |

El marco: milímetros, +z hacia quien mira, el eje del volante en el origen, la cara superior de la rueda fija un poco debajo de z = 0, donde empieza la base de la jaula. El eje de la rueda de escape queda hacia -y, el del áncora en la misma línea. La jaula exterior gira sobre un eje a lo largo de x.

### Cómo van juntas las piezas

**Dentro de la jaula** van la rueda, el áncora y el platillo de `lever-escapement` y un volante de `balance-and-spring` con un aro más chico que `escape_at`. Las distancias corresponden a la rueda de 50 mm con horquilla de 36 mm en los valores iniciales, y a la de 80 mm con horquilla de 56 mm en el ajuste grande. El pitón de la espiral va en el puente de la jaula.

**Cómo marcha.** El rodaje gira el piñón pequeño bajo la jaula. La jaula lleva el piñón de escape alrededor de la rueda fija, eso lo hace rodar, y el escape lo deja avanzar un diente a la vez. Con 80 y 8 dientes y una rueda de escape de quince, la jaula da una vuelta en 300 golpes: un minuto a cinco golpes por segundo.

**Un torbellino volante** no lleva el puente superior y su eje inferior tiene un cojinete más largo.

**Un carrusel** se mueve por la orilla. Si la rueda central también gira, en un tubo propio, la jaula puede dar la vuelta tan despacio como se quiera.

**Un segundo eje.** Se atornillan los pies de la rueda fija a la jaula exterior y se usa la base del carrusel. La corona quieta se sujeta desde afuera, a través del orificio del montante; cuando la jaula exterior gira, la orilla rueda en la corona y la jaula interior también da vueltas.

| Parámetro | Valor | Rango | Significado |
| --- | ---: | --- | --- |
| `escape_at` | 71.2 | 40–200 mm | A la rueda de escape: desde el eje del volante |
| `lever_at` | 42.3 | 20–150 mm | Al áncora: desde el eje del volante |
| `cage_height` | 34 | 14–100 mm | Altura interior: entre la base y el puente |
| `fixed_teeth` | 80 | 48–120 | Rueda fija: dientes |
| `leaves` | 8 | 6–12 | Piñón de escape: alas |
| `drive_leaves` | 14 | 10–24 | Piñón de la jaula: alas |
| `rim_teeth` | 132 | 80–200 | Carrusel: dientes en su orilla |
| `thickness` | 3 | 1.6–8 mm | Espesor: de placas y ruedas |
| `gap` | 0.6 | 0.3–2 mm | Entre niveles: espacio entre una pieza y la siguiente |
| `post_dia` | 2 | 1.2–6 mm | Pivotes: del volante, del áncora y de la rueda de escape |
| `play` | 0.15 | 0.05–0.4 mm | Juego: de todos los pivotes |
