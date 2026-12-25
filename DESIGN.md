---
name: Time Piece Studio
description: A mechanism's page is a model kit and its instruction sheet.
colors:
  kit-blue: "#1f5ae0"
  deep-blue: "#123a9c"
  kit-yellow: "#ffd21f"
  kit-mint: "#6fe3b4"
  kit-pink: "#ffa3d1"
  sheet-white: "#ffffff"
  tint-blue: "#e3ebff"
  shade-blue: "#c9d8fb"
  contact-orange: "#ff5a36"
typography:
  display:
    fontFamily: "Gabarito, 'Trebuchet MS', sans-serif"
    fontSize: "clamp(3.25rem, 7.2vw, 6rem)"
    fontWeight: 800
    lineHeight: 0.92
    letterSpacing: "-0.035em"
  headline:
    fontFamily: "Gabarito, 'Trebuchet MS', sans-serif"
    fontSize: "clamp(2.25rem, 4.6vw, 3.75rem)"
    fontWeight: 800
    lineHeight: 1.02
    letterSpacing: "-0.03em"
  part-name:
    fontFamily: "Gabarito, 'Trebuchet MS', sans-serif"
    fontSize: "2rem"
    fontWeight: 800
    lineHeight: 1.02
    letterSpacing: "-0.02em"
  moment:
    fontFamily: "Gabarito, 'Trebuchet MS', sans-serif"
    fontSize: "1.5rem"
    fontWeight: 800
    lineHeight: 1.1
    letterSpacing: "-0.015em"
  title:
    fontFamily: "Gabarito, 'Trebuchet MS', sans-serif"
    fontSize: "1.375rem"
    fontWeight: 800
    lineHeight: 1.12
    letterSpacing: "-0.02em"
  lead:
    fontFamily: "Gabarito, 'Trebuchet MS', sans-serif"
    fontSize: "1.25rem"
    fontWeight: 400
    lineHeight: 1.45
  body:
    fontFamily: "Gabarito, 'Trebuchet MS', sans-serif"
    fontSize: "1.125rem"
    fontWeight: 400
    lineHeight: 1.5
  label:
    fontFamily: "Gabarito, 'Trebuchet MS', sans-serif"
    fontSize: "1.125rem"
    fontWeight: 600
    lineHeight: 1.5
rounded:
  number: "0.5rem"
  file: "0.75rem"
  bar: "0.875rem"
  panel: "1.125rem"
  frame: "1.25rem"
  pill: "1.4rem"
  round: "50%"
spacing:
  edge: "clamp(1.25rem, 4vw, 3.75rem)"
  section: "clamp(4rem, 9vw, 7.5rem)"
  control: "2.75rem"
  control-gap: "0.75rem"
  list-top: "2.5rem"
components:
  take-bar:
    backgroundColor: "{colors.kit-yellow}"
    textColor: "{colors.deep-blue}"
    typography: "{typography.title}"
    rounded: "{rounded.bar}"
    height: "3.5rem"
  take-bar-hover:
    backgroundColor: "{colors.sheet-white}"
  run-button:
    textColor: "{colors.sheet-white}"
    typography: "{typography.label}"
    rounded: "{rounded.pill}"
    padding: "0 0.9rem"
    height: "{spacing.control}"
  run-button-hover:
    backgroundColor: "{colors.sheet-white}"
    textColor: "{colors.deep-blue}"
  step-button:
    textColor: "{colors.sheet-white}"
    rounded: "{rounded.round}"
    size: "{spacing.control}"
  step-button-hover:
    backgroundColor: "{colors.sheet-white}"
    textColor: "{colors.deep-blue}"
  view-choice:
    textColor: "{colors.sheet-white}"
    rounded: "{rounded.pill}"
    padding: "0 0.8rem"
    height: "{spacing.control}"
  view-choice-checked:
    backgroundColor: "{colors.sheet-white}"
    textColor: "{colors.deep-blue}"
  part-number:
    textColor: "{colors.sheet-white}"
  part-number-acting:
    backgroundColor: "{colors.kit-yellow}"
    textColor: "{colors.deep-blue}"
  file-row:
    textColor: "{colors.deep-blue}"
    rounded: "{rounded.file}"
    padding: "0.65rem 1rem"
    height: "3rem"
  file-row-hover:
    backgroundColor: "{colors.tint-blue}"
  unbuilt-notice:
    backgroundColor: "{colors.kit-yellow}"
    textColor: "{colors.deep-blue}"
    rounded: "{rounded.bar}"
    padding: "0.9rem 1.2rem"
  mould:
    backgroundColor: "{colors.kit-blue}"
    rounded: "{rounded.panel}"
    padding: "1.5rem"
---

# Design System: Time Piece Studio

## Overview

**Creative North Star: "The Model Kit"**

A page is a model kit and its instruction sheet. The parts of a mechanism hang, numbered, in one moulded frame. Beside them stands the thing they make. The visitor turns it, sees which part acts, and goes down the sheet to the steps and the files.

The colours are few and flat. Blue is the kit, yellow is the frame and the first part, white is the part that meets it, mint is a third part, and pink is the slowest wheel of a train. The sheet below is white with blue ink. One rounded, heavy typeface does all the work.

It is not a parts viewer: never a model in a grey box with a column of numbers at its side.

This record describes a mechanism's page, as the dead-beat anchor, the Swiss lever and the going train have it, and the landing. The code is in `packages/studio/src`; the values are in `studio.css`.

**Key Characteristics:**

- Two blues that meet at a hard edge, with yellow, white, mint and pink parts on them.
- Thick yellow lines with round corners, as a moulded frame has.
- Part numbers that light up while their part acts.
- Every shape is the outline of a real part, in millimetres.
- Flat surfaces. Only the 3D has light and shadow.

## Colors

Strong primary colours, each with one job.

### Primary

- **Kit blue** (`kit-blue`): the ground of the frame, the close-ups, the part panels and the box of missing mechanisms. On the white sheet it is the ink for step numerals, file borders and drawn lines.
- **Deep blue** (`deep-blue`): the ground where the mechanism stands, the lit cell and the footer. It is also the text colour on white, tint and yellow.

### Secondary

- **Kit yellow** (`kit-yellow`): the frame, its gates, the ruler, the wheel, the box round a part's number, the slider's thumb, the link to the files, and the notice that nobody has made the parts.

### Tertiary

- **Kit mint** (`kit-mint`): the third part of a mechanism, or what turns with the seconds hand. Nothing else.
- **Kit pink** (`kit-pink`): in a train, what turns with the hour hand. Nothing else.
- **Contact orange** (`contact-orange`): the dot where two parts touch, and the same dot in its label.

### Neutral

- **Sheet white** (`sheet-white`): the sheet, the part that meets the wheel, and text on either blue.
- **Tint blue** (`tint-blue`): the fill of parts in the line drawing, a file row under the pointer, the scrollbar's track.
- **Shade blue** (`shade-blue`): the base of a box on the landing's shelf, under its white lid. Nothing else.

White is also laid over blue at three strengths: 12% for a frame cell under the pointer, 14% for the view choice, 32% for the slider's track.

### Contrast in use

WCAG 2 ratios, computed from the hex values.

| Pair | Ratio | Use |
|---|---|---|
| White on deep blue, or the reverse | 9.95 | Any text |
| Deep blue on tint | 8.33 | Any text |
| White on the view choice (14% white over deep blue) | 6.88 | Any text |
| Yellow on deep blue, or the reverse | 6.86 | Any text |
| Mint on deep blue, or the reverse | 6.31 | Any text; used for parts only |
| White on kit blue, or the reverse | 5.84 | Any text |
| Deep blue on shade | 6.96 | Any text |
| Kit blue on shade | 4.09 | The outline of a cell |
| Kit blue on tint | 4.89 | Any text; used for drawn lines |
| White on a kit-blue cell under the pointer (12% white) | 4.64 | Any text |
| Pink on deep blue, or the reverse | 5.41 | Any text; used for parts only |
| Yellow on kit blue | 4.03 | Graphics and large text only |
| Mint on kit blue | 3.70 | A part only |
| Pink on kit blue | 3.17 | A part only |
| Orange on deep blue | 3.21 | Dot only |
| Orange on white | 3.10 | Dot only |
| Orange on yellow | 2.14 | Never alone: say the contact in words |
| Orange on mint | 1.97 | Never alone: say the contact in words |
| Orange on kit blue | 1.88 | Never alone: say the contact in words |
| Pink on white | 1.84 | Never alone: the hour hand passes behind the minute hand, with a line round each |
| Orange on pink | 1.69 | Never alone: say the contact in words |
| Mint on white | 1.58 | Never alone: the parts are told apart by their numbers and shapes |
| Pink on yellow | 1.27 | Never alone: the two wheels that meet have a deep-blue line round them |
| Mint on yellow | 1.09 | Never alone: the third part does not meet the wheel, and in a train the two have a deep-blue line round them |

### Named Rules

**The Part Keeps Its Colour Rule.** The wheel and the frame are yellow. The part that meets the wheel is white, and a third part is mint. This holds in the frame, the drawing, the 3D, the close-ups and the part panels. The one exception is the line drawing on the white sheet, where every part is tint with a kit-blue line.

**The Colour Is A Speed Rule.** A train has more parts than the kit has colours, so there a colour says what a part turns with. White turns with the minute hand, mint with the seconds hand and pink with the hour hand. A wheel that carries no hand and only passes the motion on is yellow, as the first wheel is. The hand has the colour of the wheel that carries it, so the eye goes from one to the other. A mechanism of two or three parts keeps the rule above.

**The Number Lights, Not The Part Rule.** When a part acts, its number turns from outline to solid and its cell in the frame turns deep blue. The part itself never changes colour.

**The Clear Plastic Rule.** A part that reaches over the place where parts meet is clear there, as a kit moulds a window: 26% of its colour with a thin rim in the drawings, and see-through in 3D. What passes under the others goes behind them all, at 60%. The page says in words that the clear part is solid in truth.

In a train the clear parts are the ones that the force has not reached: they stand in front of the pair that it has. They keep 12% of their colour with a rim of their own in the drawings, and 16% in 3D. The view from near leaves them out. The page says this in words too.

**The Orange Dot Rule.** Orange means «these touch here». It is used for nothing else: not an error, a link or an accent.

**The Yellow On Kit Blue Rule.** Yellow on kit blue is 4.03 to 1. Use it for graphics and for large text: 24px, or 18.66px bold, measured as drawn on the screen. Small text on blue is white.

## Typography

**Display, Body and Label Font:** Gabarito, with "Trebuchet MS" and sans-serif behind it. It is served from the site as one variable file, weights 400 to 900. There is no second typeface.

**Character:** round and heavy, like the lettering on a kit's box. Three weights are in use: 400 to read, 600 for labels and controls, 800 for headings, numbers and values.

### Hierarchy

- **Display** (`display`): the mechanism's name, once, on kit blue.
- **Headline** (`headline`): each section of the sheet and the box.
- **Part name** (`part-name`): the heading of a part.
- **Moment** (`moment`): what is happening now, beside the run button. 1.375rem on a phone.
- **Title** (`title`): the moments under their drawings, and the link to the files at normal line height. The moments are 1.1875rem on a phone.
- **Lead** (`lead`): the paragraph under a headline, at most 58ch.
- **Body** (`body`): all other text. History runs to 62ch.
- **Label** (`label`): controls, names beside the mechanism, the studio's name.

Values and the ruler use tabular figures. Text inside a drawing is sized in the drawing's own units, so it shrinks with the drawing. At 32rem and below it is set larger, and a browser check refuses any word that is drawn under 12px on a phone.

## Layout

At a desk the kit is two columns, 3 to 2, and fills the first screen up to 62rem high. The name and the frame are at the left on kit blue. The mechanism, its controls and the link to the files are at the right on deep blue, from top to bottom.

The sheet is at most 82rem wide, with `edge` at its sides and `section` above each part. Four moments are four columns, and six are two rows of three. The steps and the drawing are 6 to 5. A part is three columns, 4 to 5 to 4: its panel, its files, its numbers.

At 60rem and below there is one column: the name, then the mechanism with its controls, then the frame. The moments and the box become two columns. At 32rem and below the gaps and labels get smaller. The order of the page does not change.

Every control is at least 2.75rem in its smaller side. The text under the moment keeps its height, so the controls do not move when the words change. A moment has two lines of text at a desk, about 110 letters, and a browser check refuses one that moves the controls.

## Elevation & Depth

There are no soft shadows and no raised cards. Depth comes from the two blues and from the mechanism.

The 3D has one light from the upper left, one soft blue fill light, and real shadows between the parts. In a train they are half as dark: nearly every part stands in the shade of another, and a dark yellow is not the kit's. Its materials are plain plastic: roughness 0.42, no metal.

The cells of the box use a hard 3px yellow `box-shadow` as a line between them. It is a border, not a shadow.

## Shapes

Round corners everywhere, as moulded plastic has. Panels are 1.125rem, bars 0.875rem, file rows 0.75rem, the box 1.25rem, and pills 1.4rem. Step buttons are circles. The slider's thumb is a rounded square, like a part number.

The frame is one drawing, 112 units tall, one unit to the millimetre of the part. It is 184 wide for two parts and 235 for three, and its words are set larger in the wider one. The ten parts of a train hang in rows, 310 by 212, and on a phone in a second layout two cells wide, 210 by 420. A hand lies down in its cell. Its runner is 3.4 units thick and its gates 2, with round ends. A gate joins the frame to the part at a real point of its outline. Gates are drawn last, so a lit cell does not hide them.

**The One Number Shape Rule.** A part's number is always a rounded rectangle a little wider than tall, 12 by 10. Outside the frame it is the same shape. Only its state and its ground change: outline at rest in the kit, solid while the part acts, solid on a part's panel, blue on white in the line drawing.

**The Bare Step Rule.** A step is a bare kit-blue numeral, 2.5rem and 800, with no box. It is never read as a part's number.

## Components

### The frame

The kit's list of parts, and a way to reach them. Every cell is a link to its part below, with the number at the top left, the part at the same scale as the others, and its name in white. A ruler in millimetres fills the free cell.

- **Rest:** transparent cell, white number in a yellow outline.
- **Hover:** cell 12% white.
- **Focus:** a white line round the cell.
- **Acting:** deep-blue cell, solid yellow number.

### The mechanism and its control

The drawing is in the page as SVG. The 3D takes its place when it can. If it cannot, the drawing goes on working. With no script the drawing stays, and the controls are not shown.

- It stands still until the visitor turns it: by dragging it, by the slider, by the two step buttons, or by the run button.
- The slider is one whole period. Its white stretches are where a tooth pushes.
- The step buttons go to the middle of the next or previous moment.
- The heading names the moment. The names beside the mechanism light up with the frame.
- Three views in 3D: tilted, apart, and between them the one that shows most. For two parts that is the front. For the lever it is near: from the front too, with the lever and the roller filling the picture and only the top of the wheel in it. Apart, the dots go, dashed white lines show the axes, and no part is lit.
- Names stand at the corners, each beside its own part. In the apart view they move with the parts.
- With more than three parts, only the ones that act are named: in a list at the upper left, in the order of the force, on
  deep blue so that they can be read over a part. In the apart view each number goes with its part, and the frame has the names.
- In a train the first moment is the whole of it, with nothing lit, and then each pair that meshes has its own. The view from
  near goes along with the pair and fades at its four sides. The slider's period is an hour, so a drag moves it slowly.

### Buttons and choices

- **Link to the files:** the one solid yellow bar on the first screen. It turns white under the pointer.
- **Run and step:** white 2px outline on deep blue. They fill with white under the pointer, with deep-blue text.
- **View choice:** a pill at 14% white. The checked choice is solid white with deep-blue text.
- **Focus:** a 3px ring, 3px away from the control (2px for the view choice). On either blue the ring is white. Set it by hand where the control's own text is dark, because `currentColor` would be lost against the blue.
- There are no disabled or error states yet.

### Moment close-up

A square kit-blue panel, 26mm of the real mechanism, centred on the point of contact: the pallet, or the pin while it unlocks the wheel. A white line and two short words name a pallet the first time it is seen. In a train a close-up shows only the two parts that mesh, and the first one shows the whole.

### The line drawing

Where to drill, with the distances between the arbors, the number of each part, and what else the plate needs: the
two pins that stop the lever are solid deep blue, and their places are computed from the lever's own outline.

A train has two drawings, because its parts stand one behind another. The first is from the front, without the hands, with
numbers and no names. The second is from the side, with the front of the clock at the top: each level of a part at its
height, and the plate. Words that stand over lines have a white edge round them.

### Part

A kit-blue panel with the part and its number. Beside it: what the part does, its three files, and its numbers with their units. A number that picks from a list says the name of what it picks, and an option that is off is left out. Where there are more than three parts, how to change them is said once, above the first. Each file is one row with a 2px kit-blue border, its kind in 800 and its use and size after it.

### Notice

A yellow bar with deep-blue text says that nobody has made the parts yet. It stands above them, not in a footnote.

### The box

The next mechanisms as cells of a yellow frame on kit blue: four columns, two on a phone.

**The Empty Cell Rule.** A mechanism with no page keeps its cell, with its name and nothing else. No picture, no lock, no date.

### The landing's shelf

A wall of kit blue with yellow boards from side to side. Every kind of watch and clock is a box on it. One box is
pulled out and stands open on the first board, and its place on the shelf is a dashed outline that leads to it.

- **Box:** a white lid with the name, over a narrower base in shade blue. The base says how many of its mechanisms have a
  page, in words and with one small cell for each. A box with something made has a yellow lid.
- **Hover, and while it is open:** the lid lifts and tilts. **Focus:** the white ring.
- **Rows are full.** The build gives each box more columns for a longer name, then fills the row. Only the last row can be short.
- **Open:** what a box holds appears under its own row, as cells of a yellow frame: up to five side by side, or two even
  rows. A yellow cell keeps a kit-blue line inside its edge, so that two side by side are two. Each box has an address, and
  opening one needs no script.
- **The open box:** the mechanism in a large deep-blue cell, what is still to come in small empty ones, the slider, the
  name of what is shown and one yellow button. It is a drawing. The 3D is on the mechanism's page.
- **The list:** every mechanism by what it does. A yellow name has its page, a small empty cell stands before one that is
  next, and the rest are plain. An outline round a name is kept for buttons.
- 24 columns above 89rem of window, the same with smaller lettering down to 77.5rem, 12 below that, two boxes to a row at 46rem.

### Motion

- **The Real Moment Rule.** Every drawing of the mechanism takes its angles from the law of motion at one real moment. Never pose parts by eye.
- A lid lifts in 260ms (`cubic-bezier(0.16, 1, 0.3, 1)`).
- Fills and grounds change in 160ms. A change of view takes 520ms and slows to its end (`1 - (1 - t)^4`).
- With reduced motion, a change of view is immediate, transitions are off and scrolling does not glide. The visitor can still turn the mechanism.

### Making the next page

1. Take the parts from one pinned commit of the Commons with `scripts/build-parts.py`. Never draw a part here.
2. Write the law of motion in `packages/motion`: its moments, its angles and its points of contact. Check it against the Commons' proof.
3. Number the parts. Of two or three, the wheel is yellow, the part that meets it is white and a third part is mint. Of more, a colour is a speed, as in a train. If neither rule fits, decide a new one, then add it to this file.
4. Write the words in Spanish and English in one words file, in the shape of `mechanism-words.ts`. Each moment has a name and a sentence or two, of 110 letters at most. The page uses the same words in the stage and on the sheet.
5. Keep the order: name, frame and mechanism; the moments; the steps and the drawing; the parts; the history with its sources; the box.
6. Give the mechanism a model in `models.ts`: its parts in their places, how far each turns, where they touch, and which one acts in each moment. The drawings, the 3D, the slider and its buttons work from it.
7. Give its page in a file of its own, as `swiss-lever.ts` does: the frame's cells and gates, the names in the close-ups, and the line drawing's distances. Parts that stand one behind another are a stack, as in `going-train.ts`. If it needs what `mechanism-page.ts` does not have, add it there for every page.
8. Look at the page with 3D, without it, without script and with reduced motion, at a desk and on a phone, in both languages.
9. Set the mechanism's `page` in the catalogue and add it to `pages.ts` in the same change. A page can cover two
   mechanisms that only make sense together, as the going train's does with the motion work. Its cell then leaves the box and
   turns yellow on the landing.

## Do's and Don'ts

### Do:

- **Do** keep a part's colour and number the same wherever it is shown on blue.
- **Do** say on the page what is drawn otherwise than it is, and why.
- **Do** light the number and the cell of the part that acts, both in the frame and beside the mechanism.
- **Do** put the moment in words every time the dot shows it.
- **Do** put the drawing in the page first, then let the 3D take its place.
- **Do** write every dimension with its unit, in millimetres or degrees.
- **Do** say that nobody has made the parts, above the parts, for as long as it is true.
- **Do** keep an empty cell for each mechanism that comes next.

### Don't:

- **Don't** set small text in yellow on kit blue. It is 4.03 to 1.
- **Don't** use orange for anything but contact.
- **Don't** recolour, glow or enlarge a part to show that it acts.
- **Don't** put a step's numeral in a box, or a part's number in any other shape.
- **Don't** start the mechanism by itself.
- **Don't** add a second typeface, a soft shadow or a grey viewer.
- **Don't** show a photograph, a figure of accuracy or a word that suggests somebody has built these parts.
- **Don't** use a maker's logo, dial or design. A maker's name belongs in the history, with its source.
