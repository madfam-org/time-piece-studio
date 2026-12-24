import type { DeadBeatStage } from '@time-piece-studio/motion'
import type { Language } from './language.ts'

/** The numbers the words need, already written for a reader. */
export interface Figures {
  readonly teeth: string
  readonly wheelThickness: string
  readonly anchorThickness: string
  readonly bore: string
  readonly centreDistance: string
  readonly leastSwing: string
  readonly secondsPerTurn: string
}

export interface MechanismWords {
  readonly title: string
  readonly description: string
  readonly lead: string
  readonly otherLanguage: string
  readonly still: string
  readonly frame: string
  readonly contact: string
  readonly pallets: { readonly entry: readonly [string, string]; readonly exit: readonly [string, string] }
  readonly loose: { readonly name: string; readonly text: string }
  readonly controls: Readonly<Record<'turn' | 'hint' | 'back' | 'forward' | 'run' | 'stop' | 'view' | 'front' | 'angle' | 'apart', string>>
  readonly take: string
  readonly beatHeading: string
  readonly beatIntro: string
  readonly stages: Readonly<Record<DeadBeatStage, { readonly name: string; readonly text: string }>>
  readonly buildHeading: string
  readonly buildSteps: readonly { readonly name: string; readonly text: string }[]
  readonly buildMissing: string
  readonly drawing: { readonly label: string; readonly distance: string; readonly holes: string }
  readonly partsHeading: string
  readonly unbuilt: string
  readonly jobs: Readonly<Record<'escape-wheel' | 'escapement-pallets', string>>
  readonly files: Readonly<Record<'step' | '3mf' | 'stl', string>>
  readonly filesHeading: string
  readonly numbersHeading: string
  readonly change: string
  readonly historyHeading: string
  readonly nextHeading: string
  readonly nextIntro: (covered: number, all: number) => string
  readonly source: string
  readonly licence: string
}

export const DEAD_BEAT_WORDS: Readonly<Record<Language, (n: Figures) => MechanismWords>> = {
  es: (n) => ({
    title: 'Áncora de reposo',
    description: 'El escape de los relojes de péndulo de precisión: gíralo a mano, entiende sus dos piezas y llévate sus archivos.',
    lead: 'La parte del reloj de péndulo que deja avanzar la rueda un diente a la vez. Gírala aquí y luego hazla.',
    otherLanguage: 'English',
    still: 'Una rueda con dientes en punta y, encima, un áncora de dos brazos. Un diente descansa en la paleta izquierda.',
    frame: 'Las dos piezas en su marco, a la misma escala',
    contact: 'punto de contacto',
    pallets: { entry: ['paleta de', 'entrada'], exit: ['paleta de', 'salida'] },
    loose: { name: 'Fuera de su lugar', text: 'Cada pieza sigue girando en su propio eje. Júntalas para ver dónde se tocan.' },
    controls: {
      turn: 'Un vaivén del péndulo', hint: 'Arrastra para girarlo', back: 'Momento anterior', forward: 'Momento siguiente',
      run: 'Echar a andar', stop: 'Parar', view: 'Vista', front: 'De frente', angle: 'En ángulo', apart: 'Separadas',
    },
    take: 'Llévate las piezas',
    beatHeading: 'Un vaivén, cuatro momentos',
    beatIntro: 'El péndulo mueve el áncora. La rueda sólo avanza cuando el áncora la suelta: un diente en cada vaivén completo. Entre un avance y otro queda quieta y nunca retrocede: por eso se llama de reposo. El punto naranja marca dónde se tocan.',
    stages: {
      'entry-rest': { name: 'Reposo en la entrada', text: 'Un diente descansa en la paleta de entrada. El péndulo sigue su camino y la rueda no se mueve.' },
      'entry-impulse': { name: 'Impulso en la entrada', text: 'El diente llega a la cara inclinada, la empuja y le da fuerza al péndulo.' },
      'exit-rest': { name: 'Reposo en la salida', text: 'El diente se fue. Otro cayó en la paleta de salida, y la rueda vuelve a quedar quieta.' },
      'exit-impulse': { name: 'Impulso en la salida', text: 'Ahora empuja este diente, hacia el otro lado. Al soltarse, cae el siguiente en la entrada.' },
    },
    buildHeading: 'Arma el par',
    buildSteps: [
      { name: 'Haz las dos piezas.', text: `La rueda lleva ${n.wheelThickness} de espesor y el áncora ${n.anchorThickness}: así una siempre alcanza a la otra.` },
      { name: 'Perfora la placa.', text: `Dos agujeros para ejes de ${n.bore}, a ${n.centreDistance} uno del otro. Esa distancia es la que más importa.` },
      { name: 'Pon la rueda abajo y el áncora arriba.', text: 'Vista de frente, la rueda gira como las manecillas del reloj.' },
      { name: 'Une el áncora a un péndulo.', text: `Tiene que pasar de ${n.leastSwing} a cada lado. Con menos, ningún diente sale y el reloj se para.` },
      { name: 'Dale fuerza a la rueda.', text: `Con un péndulo que tarda un segundo en cada ida, sus ${n.teeth} dientes dan una vuelta en ${n.secondsPerTurn} segundos.` },
    ],
    buildMissing: 'Aquí no vienen los ejes, la placa, el péndulo ni la pesa.',
    drawing: { label: `Dibujo del par armado: ${n.centreDistance} entre los dos ejes`, distance: n.centreDistance, holes: `2 ejes de ${n.bore}` },
    partsHeading: 'Las piezas',
    unbuilt: 'Nadie ha hecho todavía estas piezas. Su movimiento está comprobado con cálculo, no en un taller.',
    jobs: {
      'escape-wheel': 'La última rueda del tren. Recibe la fuerza de la pesa y la entrega, diente por diente. Su cara delantera está rebajada para que sólo toque la punta.',
      'escapement-pallets': 'Detiene la rueda y la suelta. Sus caras de reposo son arcos alrededor de su propio eje: por eso la rueda no retrocede.',
    },
    files: { step: 'para CAD', '3mf': 'para imprimir en 3D', stl: 'para imprimir en 3D' },
    filesHeading: 'Archivos',
    numbersHeading: 'Medidas',
    change: 'Para cambiar sus medidas, esta pieza estará en Yantra4D, el configurador de los comunes. Todavía no se publica ahí.',
    historyHeading: 'De dónde viene',
    nextHeading: 'Lo que falta en la caja',
    nextIntro: (covered, all) => `De ${all} mecanismos en la lista, ${covered === 1 ? 'uno tiene' : `${covered} tienen`} su página. Éstos son los siguientes.`,
    source: 'Las piezas, en los comunes',
    licence: 'Las piezas llevan la licencia CERN-OHL-W-2.0: puedes hacerlas, cambiarlas y compartirlas.',
  }),
  en: (n) => ({
    title: 'Dead-beat anchor',
    description: 'The escapement of precision pendulum clocks: turn it by hand, understand its two parts and take their files.',
    lead: 'The part of a pendulum clock that lets its wheel advance one tooth at a time. Turn it here, then make it.',
    otherLanguage: 'Español',
    still: 'A wheel with pointed teeth and, above it, an anchor with two arms. A tooth rests on the left pallet.',
    frame: 'Both parts in their frame, at the same scale',
    contact: 'point of contact',
    pallets: { entry: ['entry', 'pallet'], exit: ['exit', 'pallet'] },
    loose: { name: 'Out of place', text: 'Each part still turns on its own arbor. Put them together to see where they touch.' },
    controls: {
      turn: 'One swing of the pendulum and back', hint: 'Drag to turn it', back: 'Previous moment', forward: 'Next moment',
      run: 'Let it run', stop: 'Stop', view: 'View', front: 'Front', angle: 'Tilted', apart: 'Apart',
    },
    take: 'Take the parts',
    beatHeading: 'One swing, four moments',
    beatIntro: 'The pendulum moves the anchor. The wheel turns only when the anchor lets it go: one tooth for each swing there and back. In between it stands dead still and never turns back, which is where the name comes from. The orange dot marks where they touch.',
    stages: {
      'entry-rest': { name: 'Rest on the entry pallet', text: 'A tooth rests on the entry pallet. The pendulum swings on and the wheel does not move.' },
      'entry-impulse': { name: 'Push on the entry pallet', text: 'The tooth reaches the sloping face, pushes it and gives the pendulum its strength.' },
      'exit-rest': { name: 'Rest on the exit pallet', text: 'The tooth has gone. Another fell on the exit pallet, and the wheel stands still again.' },
      'exit-impulse': { name: 'Push on the exit pallet', text: 'Now this tooth pushes, the other way. When it leaves, the next one falls on the entry pallet.' },
    },
    buildHeading: 'Put the pair together',
    buildSteps: [
      { name: 'Make both parts.', text: `The wheel is ${n.wheelThickness} thick and the anchor ${n.anchorThickness}, so that one always reaches the other.` },
      { name: 'Drill the plate.', text: `Two holes for ${n.bore} arbors, ${n.centreDistance} apart. That distance matters more than any other.` },
      { name: 'Set the wheel below and the anchor above.', text: 'Seen from the front, the wheel turns clockwise.' },
      { name: 'Join the anchor to a pendulum.', text: `It must swing more than ${n.leastSwing} to each side. With less, no tooth gets away and the clock stops.` },
      { name: 'Give the wheel some force.', text: `With a pendulum that takes one second each way, its ${n.teeth} teeth go round in ${n.secondsPerTurn} seconds.` },
    ],
    buildMissing: 'The arbors, the plate, the pendulum and the weight are not included.',
    drawing: { label: `Drawing of the pair in place: ${n.centreDistance} between the two arbors`, distance: n.centreDistance, holes: `2 arbors of ${n.bore}` },
    partsHeading: 'The parts',
    unbuilt: 'Nobody has made these parts yet. Their motion is proved by calculation, not in a workshop.',
    jobs: {
      'escape-wheel': 'The last wheel of the train. It takes the force of the weight and hands it on, tooth by tooth. Its leading face is cut back so that only the tip touches.',
      'escapement-pallets': 'It stops the wheel and lets it go. Its locking faces are arcs about its own arbor, which is why the wheel never turns back.',
    },
    files: { step: 'for CAD', '3mf': 'for 3D printing', stl: 'for 3D printing' },
    filesHeading: 'Files',
    numbersHeading: 'Dimensions',
    change: 'To change its dimensions, this part will be in Yantra4D, the configurator of the commons. It is not published there yet.',
    historyHeading: 'Where it comes from',
    nextHeading: 'Still missing from the box',
    nextIntro: (covered, all) => `Of the ${all} mechanisms on the list, ${covered === 1 ? 'one has' : `${covered} have`} a page. These come next.`,
    source: 'The parts, in the commons',
    licence: 'The parts carry the CERN-OHL-W-2.0 licence: you can make them, change them and share them.',
  }),
}

/** History says who made what, and when, each line with the page it was read on. */
export const DEAD_BEAT_HISTORY: readonly { readonly es: string; readonly en: string; readonly source: string; readonly name: string }[] = [
  {
    es: 'En el verano de 1676, Thomas Tompion entregó al Observatorio de Greenwich dos relojes con péndulos de unos cuatro metros. Derek Howse los estudió en «The Tompion Clocks at Greenwich and the dead-beat escapement», de 1970 y 1971.',
    en: 'In the summer of 1676, Thomas Tompion delivered two clocks to the observatory at Greenwich, with pendulums about four metres long. Derek Howse studied them in “The Tompion Clocks at Greenwich and the dead-beat escapement”, of 1970 and 1971.',
    source: 'https://www.royalobservatorygreenwich.org/articles.php?article=1381',
    name: 'Decoding Flamsteed, Royal Observatory Greenwich',
  },
  {
    es: 'Hacia 1725, George Graham hizo para el mismo observatorio un reloj que conserva su áncora de reposo original.',
    en: 'About 1725, George Graham made a clock for the same observatory that still has its original dead-beat escapement.',
    source: 'https://www.royalobservatorygreenwich.org/articles.php?article=1182',
    name: 'Astronomical Regulator: Graham 2, Royal Observatory Greenwich',
  },
]

export const DEAD_BEAT_DOUBT = {
  es: 'Quién la inventó se sigue discutiendo, y esta página no lo da por resuelto.',
  en: 'Who invented it is still argued over, and this page does not settle it.',
} as const
