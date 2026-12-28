import type { SwissLeverStage } from '@time-piece-studio/motion'
import type { Language } from './language.ts'
import type { EscapementWords, HistoryLine } from './mechanism-words.ts'

/** The numbers the words need, already written for a reader. */
export interface Figures {
  readonly teeth: string
  readonly thickness: string
  readonly bore: string
  readonly wheelToLever: string
  readonly leverToStaff: string
  readonly leverSwing: string
  readonly stopsApart: string
  readonly stopsAbove: string
  readonly under: string
  readonly leastSwing: string
  readonly secondsPerTurn: string
}

export type SwissLeverWords = EscapementWords<SwissLeverStage, 'wheel' | 'lever' | 'roller'>

export const SWISS_LEVER_WORDS: Readonly<Record<Language, (n: Figures) => SwissLeverWords>> = {
  es: (n) => ({
    title: 'Áncora suiza',
    description: 'El escape de casi todos los relojes mecánicos de pulsera: gíralo a mano, entiende sus tres piezas y llévate sus archivos.',
    lead: 'Lo que hace tictac en casi todos los relojes mecánicos de pulsera. Gíralo aquí y luego hazlo, mucho más grande que en un reloj.',
    still: 'Abajo, una rueda con dientes de punta ancha. Encima, un áncora con dos paletas y una horquilla. Arriba, un platillo redondo con un perno. Un diente descansa en la paleta izquierda.',
    frame: 'Las tres piezas en su marco, a la misma escala',
    contact: 'puntos de contacto',
    pallets: { entry: ['paleta de', 'entrada'], exit: ['paleta de', 'salida'] },
    loose: { name: 'Fuera de su lugar', text: 'Cada pieza sigue girando en su propio eje. Júntalas para ver dónde se tocan.' },
    controls: {
      turn: 'Un vaivén del volante', hint: 'Arrastra para girarlo', back: 'Momento anterior', forward: 'Momento siguiente',
      run: 'Echar a andar', stop: 'Parar', view: 'Vista', angle: 'Completa', near: 'De cerca', apart: 'Separadas',
    },
    take: 'Llévate las piezas',
    beatHeading: 'Un vaivén, seis momentos',
    beatIntro: 'El volante gira libre casi todo el tiempo. Sólo toca el áncora un instante en cada ida: la gira, suelta un diente y recibe un empujón. La rueda avanza un diente en cada vaivén completo. Los puntos naranjas marcan dónde se tocan.',
    beatNote: 'La elipse es el perno que lleva el platillo. Queda debajo de su mesa, el disco grande, que aquí es transparente para que se vea. En un reloj, el volante gira mucho más de lo que ves aquí.',
    stages: {
      'entry-rest': { name: 'Reposo en la entrada', text: 'Un diente descansa en la paleta y aprieta el áncora contra su tope. El volante gira libre: nada lo toca.' },
      'entry-unlock': { name: 'Desbloqueo en la entrada', text: 'La elipse entra en la horquilla y gira el áncora. La rueda retrocede un poco y el diente queda libre.' },
      'entry-impulse': { name: 'Impulso en la entrada', text: 'El diente empuja la paleta y la horquilla empuja la elipse. Así recibe su fuerza el volante.' },
      'exit-rest': { name: 'Reposo en la salida', text: 'El diente se fue y otro cayó en la paleta de salida: el tic. El volante sigue solo.' },
      'exit-unlock': { name: 'Desbloqueo en la salida', text: 'El volante regresa. La elipse vuelve a entrar y gira el áncora hacia el otro lado.' },
      'exit-impulse': { name: 'Impulso en la salida', text: 'Ahora empuja este diente, hacia el otro lado. Al soltarse, cae el siguiente en la entrada: el tac.' },
    },
    buildHeading: 'Arma las tres piezas',
    buildSteps: [
      { name: 'Haz las tres piezas.', text: `La rueda y el áncora llevan ${n.thickness} de espesor y van al mismo nivel. Las tres giran en ejes de ${n.bore}.` },
      { name: 'Perfora la placa.', text: `Tres agujeros en línea recta: ${n.wheelToLever} de la rueda al áncora y ${n.leverToStaff} del áncora al volante. Esas distancias son las que más importan.` },
      { name: 'Pon dos topes.', text: `Son dos pernos de ${n.bore}, a ${n.stopsApart} uno del otro y ${n.stopsAbove} arriba del eje del áncora. Entre ellos, el áncora gira ${n.leverSwing} en total.` },
      { name: 'Deja aire debajo del áncora.', text: `Ahí pasan el dardo y el platillo chico: necesitan más de ${n.under} hasta la placa.` },
      { name: 'Pon la rueda, y luego las otras dos juntas.', text: 'Mete la horquilla entre los dos discos del platillo, con la elipse en su ranura, y baja las dos piezas al mismo tiempo a sus ejes. Vista de frente, la rueda gira como las manecillas del reloj.' },
      { name: 'Une el platillo a un volante con su espiral.', text: `Tiene que pasar de ${n.leastSwing} a cada lado. Con menos, la elipse nunca sale de la horquilla.` },
      { name: 'Dale fuerza a la rueda.', text: `Con un volante que tarda un segundo en cada ida, sus ${n.teeth} dientes dan una vuelta en ${n.secondsPerTurn} segundos.` },
    ],
    buildMissing: 'Aquí no vienen los ejes, la placa, los topes, el volante, su espiral ni lo que mueve la rueda.',
    drawing: {
      label: `Dibujo de las tres piezas armadas: ${n.wheelToLever} entre el eje de la rueda y el del áncora, y ${n.leverToStaff} entre el del áncora y el del volante`,
      holes: `3 ejes de ${n.bore}`, stops: '2 topes',
    },
    partsHeading: 'Las piezas',
    unbuilt: 'Nadie ha hecho todavía estas piezas. Su movimiento está comprobado con cálculo, no en un taller.',
    jobs: {
      wheel: 'La última rueda del tren. Cada diente termina en una cara ancha e inclinada: con ella da una parte del empuje, y la paleta da el resto.',
      lever: 'Detiene la rueda y la suelta. Sus caras de reposo están inclinadas: por eso la propia rueda la mantiene contra su tope. Abajo lleva el dardo, que no la deja cambiar de lado antes de tiempo.',
      roller: 'Va en el eje del volante. Su elipse entra en la horquilla, gira el áncora y recibe el empuje. El platillo chico, abajo, trabaja con el dardo.',
    },
    files: { step: 'para CAD', '3mf': 'para imprimir en 3D', stl: 'para imprimir en 3D' },
    filesHeading: 'Archivos',
    numbersHeading: 'Medidas',
    change: 'Para cambiar sus medidas, esta pieza estará en Yantra4D, el configurador de los comunes. Todavía no se publica ahí.',
    historyHeading: 'De dónde viene',
    nextHeading: 'Lo que falta en la caja',
    nextIntro: (covered, all) => `De ${all} mecanismos en la lista, ${covered === 1 ? 'uno tiene' : `${covered} tienen`} su página. Éstos son los siguientes.`,
  }),
  en: (n) => ({
    title: 'Swiss lever',
    description: 'The escapement in nearly every mechanical wristwatch: turn it by hand, understand its three parts and take their files.',
    lead: 'What ticks inside nearly every mechanical wristwatch. Turn it here, then make it, much larger than in a watch.',
    still: 'At the bottom, a wheel with broad-tipped teeth. Above it, a lever with two pallets and a fork. At the top, a round roller with a pin. A tooth rests on the left pallet.',
    frame: 'All three parts in their frame, at the same scale',
    contact: 'points of contact',
    pallets: { entry: ['entry', 'pallet'], exit: ['exit', 'pallet'] },
    loose: { name: 'Out of place', text: 'Each part still turns on its own arbor. Put them together to see where they touch.' },
    controls: {
      turn: 'One swing of the balance and back', hint: 'Drag to turn it', back: 'Previous moment', forward: 'Next moment',
      run: 'Let it run', stop: 'Stop', view: 'View', angle: 'Whole', near: 'Close up', apart: 'Apart',
    },
    take: 'Take the parts',
    beatHeading: 'One swing, six moments',
    beatIntro: 'The balance swings free almost all the time. It touches the lever only for an instant each way: it turns the lever, lets a tooth go and is given a push. The wheel advances one tooth for each swing there and back. The orange dots mark where they touch.',
    beatNote: 'The impulse pin stands on the roller, under its table, the large disc. The table is see-through here so that you can see the pin. In a watch, the balance swings much further than you see here.',
    stages: {
      'entry-rest': { name: 'Rest on the entry pallet', text: 'A tooth rests on the pallet and presses the lever against its stop. The balance swings free: nothing touches it.' },
      'entry-unlock': { name: 'Unlocking the entry pallet', text: 'The pin enters the fork and turns the lever. The wheel turns back a little and the tooth comes free.' },
      'entry-impulse': { name: 'Push on the entry pallet', text: 'The tooth pushes the pallet and the fork pushes the pin. This is what keeps the balance going.' },
      'exit-rest': { name: 'Rest on the exit pallet', text: 'The tooth has gone and another has fallen on the exit pallet: the tick. The balance swings on alone.' },
      'exit-unlock': { name: 'Unlocking the exit pallet', text: 'The balance comes back. The pin enters the fork again and turns the lever the other way.' },
      'exit-impulse': { name: 'Push on the exit pallet', text: 'Now this tooth pushes, the other way. When it leaves, the next one falls on the entry pallet: the tock.' },
    },
    buildHeading: 'Put the three together',
    buildSteps: [
      { name: 'Make the three parts.', text: `The wheel and the lever are ${n.thickness} thick and stand at the same level. All three turn on ${n.bore} arbors.` },
      { name: 'Drill the plate.', text: `Three holes in a straight line: ${n.wheelToLever} from the wheel to the lever, and ${n.leverToStaff} from the lever to the balance. Those distances matter more than any other.` },
      { name: 'Set two stops.', text: `They are two ${n.bore} pins, ${n.stopsApart} apart and ${n.stopsAbove} above the lever's arbor. Between them the lever turns ${n.leverSwing} in all.` },
      { name: 'Leave room under the lever.', text: `The guard finger and the small roller pass there: they need more than ${n.under} above the plate.` },
      { name: 'Put in the wheel, then the other two together.', text: 'Slide the fork between the two discs of the roller, with the pin in its slot, and lower both parts onto their arbors at the same time. Seen from the front, the wheel turns clockwise.' },
      { name: 'Join the roller to a balance with its hairspring.', text: `It must swing more than ${n.leastSwing} to each side. With less, the pin never leaves the fork.` },
      { name: 'Give the wheel some force.', text: `With a balance that takes one second each way, its ${n.teeth} teeth go round in ${n.secondsPerTurn} seconds.` },
    ],
    buildMissing: 'The arbors, the plate, the stops, the balance, its hairspring and what drives the wheel are not included.',
    drawing: {
      label: `Drawing of the three parts in place: ${n.wheelToLever} between the arbors of the wheel and the lever, and ${n.leverToStaff} between the lever's arbor and the balance staff`,
      holes: `3 arbors of ${n.bore}`, stops: '2 stops',
    },
    partsHeading: 'The parts',
    unbuilt: 'Nobody has made these parts yet. Their motion is proved by calculation, not in a workshop.',
    jobs: {
      wheel: 'The last wheel of the train. Each tooth ends in a broad sloping face: it gives one part of the push with it, and the pallet gives the rest.',
      lever: 'It stops the wheel and lets it go. Its locking faces lean, so the wheel itself holds the lever against its stop. Underneath is the guard finger, which keeps it from changing sides too early.',
      roller: 'It sits on the balance staff. Its pin enters the fork, turns the lever and takes the push. The small roller underneath works with the guard finger.',
    },
    files: { step: 'for CAD', '3mf': 'for 3D printing', stl: 'for 3D printing' },
    filesHeading: 'Files',
    numbersHeading: 'Dimensions',
    change: 'To change its dimensions, this part will be in Yantra4D, the configurator of the commons. It is not published there yet.',
    historyHeading: 'Where it comes from',
    nextHeading: 'Still missing from the box',
    nextIntro: (covered, all) => `Of the ${all} mechanisms on the list, ${covered === 1 ? 'one has' : `${covered} have`} a page. These come next.`,
  }),
}

export const SWISS_LEVER_HISTORY: readonly HistoryLine[] = [
  {
    es: 'Un reloj de mesa experimental de Thomas Mudge, de entre 1750 y 1755, está en el Museo Británico. El museo cree que lleva su primer escape de áncora libre.',
    en: 'An experimental table clock by Thomas Mudge, made between 1750 and 1755, is in the British Museum. The museum believes that it holds his first lever escapement.',
    source: 'https://artsandculture.google.com/asset/experimental-table-clock-by-thomas-mudge/MwEpoWOzasmXzA',
    name: 'Experimental table clock by Thomas Mudge, British Museum',
  },
  {
    es: 'En 1770, Mudge hizo un reloj portátil que fue de la reina Carlota. La Colección Real británica dice que parece ser el primero de su tipo con este escape.',
    en: 'In 1770, Mudge made a watch that belonged to Queen Charlotte. The Royal Collection says that it appears to be the first watch with this escapement.',
    source: 'https://artsandculture.google.com/asset/queen-charlotte-s-lever-watch-and-pedestal-thomas-mudge/4gHGjem90uOq9w',
    name: 'Queen Charlotte’s lever watch, Royal Collection Trust',
  },
  {
    es: 'En Ginebra, Georges Leschot (1800-1884) perfeccionó el escape de áncora y creó herramientas para fabricarlo a máquina.',
    en: 'In Geneva, Georges Leschot (1800–1884) improved the lever escapement and made tools to produce it by machine.',
    source: 'https://hls-dhs-dss.ch/fr/articles/029998/2009-11-18/',
    name: 'Leschot, Georges, Dictionnaire historique de la Suisse',
  },
]

export const SWISS_LEVER_DOUBT = {
  es: 'Cuándo tomó la forma que hoy se llama suiza no está claro, y esta página no lo da por resuelto.',
  en: 'When it took the form now called Swiss is not clear, and this page does not settle it.',
} as const
