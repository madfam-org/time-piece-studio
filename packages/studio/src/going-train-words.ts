import type { GoingTrainPair } from '@time-piece-studio/motion'
import type { Language } from './language.ts'
import type { HistoryLine, MechanismWords } from './mechanism-words.ts'
import type { GoingTrainStage, TrainPart } from './models.ts'

/** The numbers the words need, already written for a reader, and the teeth that they count with. */
export interface Figures {
  readonly counts: Readonly<Record<GoingTrainPair, { readonly teeth: number; readonly leaves: number }>>
  readonly barrelHours: number
  readonly minuteHours: number
  readonly hourHours: number
  readonly thickness: string
  readonly thin: string
  readonly air: string
  readonly between: string
  readonly plate: string
  readonly barrelCentre: string
  readonly centreSeconds: string
  readonly centreThird: string
  readonly thirdSeconds: string
  readonly centrePost: string
  readonly barrelArbor: string
  readonly centreArbor: string
  readonly thirdArbor: string
  readonly secondsArbor: string
  readonly postDia: string
}

export interface GoingTrainWords extends MechanismWords<GoingTrainStage, TrainPart> {
  /** The drawing from the side: what it shows, and the words that stand in it. */
  readonly side: { readonly label: string; readonly plate: string; readonly back: string; readonly front: string }
  /** The distances between arbors, as the drawing writes them. */
  readonly shorts: Pick<Figures, 'barrelCentre' | 'centreSeconds' | 'centreThird' | 'thirdSeconds' | 'centrePost'>
}

const times = ({ counts }: Figures, pair: GoingTrainPair): number => counts[pair].teeth / counts[pair].leaves

export const GOING_TRAIN_WORDS: Readonly<Record<Language, (n: Figures) => GoingTrainWords>> = {
  es: (n) => ({
    title: 'Rodaje',
    description: 'Cómo llega la fuerza del muelle a las manecillas: gira las ruedas a mano, sigue cada pareja y llévate los archivos de sus diez piezas.',
    lead: 'Las ruedas que llevan la fuerza del muelle a las tres manecillas. Gíralas aquí y luego hazlas, del tamaño de un reloj de pared.',
    still: 'Vistas de frente, unas delante de otras: abajo el barrilete; en medio la rueda de centro; a la derecha la rueda tercera; arriba el piñón de segundos. Delante, tres ruedas más chicas y tres manecillas, que marcan las diez y ocho.',
    frame: 'Las diez piezas en su marco, a la misma escala',
    contact: 'puntos de contacto',
    loose: { name: 'Fuera de su lugar', text: 'Así se apilan, del barrilete al minutero. Júntalas para ver cómo engranan.' },
    controls: {
      turn: 'Una hora del reloj', hint: 'Arrastra para girarlo', back: 'Pareja anterior', forward: 'Pareja siguiente',
      run: 'Echar a andar', stop: 'Parar', view: 'Vista', angle: 'Completa', near: 'De cerca', apart: 'Separadas',
    },
    take: 'Llévate las piezas',
    beatHeading: 'Una hora, cinco parejas',
    beatIntro: 'La fuerza sale del muelle, dentro del barrilete, y pasa de una pareja a la siguiente. En las tres primeras empuja la rueda grande: el piñón gira más rápido y con menos fuerza. En las dos últimas empuja el piñón, y todo va más lento, hasta la manecilla de horas. Aquí una hora pasa en un minuto.',
    beatNote: 'La fuerza va hacia las manecillas, pero el paso viene de regreso: sin un escape en el otro extremo, el rodaje se descargaría de golpe. Lo que la fuerza todavía no alcanza es transparente aquí, para que veas lo que hay detrás. En realidad, todo es sólido.',
    stages: {
      whole: { name: 'Todo el rodaje', text: 'Todas las ruedas giran al mismo tiempo. Avanza un paso para seguir la fuerza, de una pareja a la siguiente.' },
      'barrel-centre': {
        name: 'Del barrilete al centro',
        text: `${n.counts['barrel-centre'].teeth} dientes empujan un piñón de ${n.counts['barrel-centre'].leaves}: el centro da ${times(n, 'barrel-centre')} vueltas por cada una del barrilete. Es una cada hora.`,
      },
      'centre-third': {
        name: 'Del centro a la tercera',
        text: `La rueda de centro tiene ${n.counts['centre-third'].teeth} dientes y empuja un piñón de ${n.counts['centre-third'].leaves}. La rueda tercera da ${times(n, 'centre-third')} vueltas cada hora.`,
      },
      'third-seconds': {
        name: 'De la tercera a los segundos',
        text: `${n.counts['third-seconds'].teeth} dientes contra ${n.counts['third-seconds'].leaves}: el piñón de segundos da ${times(n, 'centre-third') * times(n, 'third-seconds')} vueltas cada hora. Con él gira el segundero.`,
      },
      'cannon-minute': {
        name: 'Del centro a los minutos',
        text: `El cañón gira con el centro y lleva el minutero. Sus ${n.counts['cannon-minute'].leaves} dientes empujan ${n.counts['cannon-minute'].teeth}: ${times(n, 'cannon-minute')} veces más lento.`,
      },
      'minute-hour': {
        name: 'De los minutos a las horas',
        text: `${n.counts['minute-hour'].leaves} dientes empujan ${n.counts['minute-hour'].teeth}: ${times(n, 'minute-hour')} veces más lento. ${times(n, 'cannon-minute')} por ${times(n, 'minute-hour')} son ${n.hourHours}: una vuelta en ${n.hourHours} horas.`,
      },
    },
    buildHeading: 'Arma el rodaje',
    buildSteps: [
      { name: 'Haz las diez piezas.', text: `Las ruedas del rodaje llevan ${n.thickness} de espesor. Las tres que van delante de la placa, ${n.thin}.` },
      { name: 'Perfora las dos placas.', text: `Desde el centro: el barrilete a ${n.barrelCentre}, los segundos a ${n.centreSeconds} y la tercera a ${n.centreThird}. De la tercera a los segundos hay ${n.thirdSeconds}. Esas distancias son las que más importan.` },
      { name: 'Pon el poste.', text: `Va sólo en la placa de adelante, a ${n.centrePost} del centro. Mide ${n.postDia} de grueso y ahí gira la rueda de minutos.` },
      { name: 'Haz los ejes.', text: `De ${n.barrelArbor} para el barrilete, ${n.centreArbor} para el centro, ${n.thirdArbor} para la tercera y ${n.secondsArbor} para los segundos.` },
      { name: 'Monta el rodaje entre las placas.', text: `Deja ${n.between} entre ellas. Cada pieza va a la altura que muestra el dibujo de lado, con ${n.air} libre entre una rueda y la siguiente.` },
      { name: 'Pon las otras tres ruedas delante.', text: 'El piñón de cañón entra apretado en el eje del centro. La rueda de horas gira libre sobre él, y la de minutos, en su poste.' },
      { name: 'Pon las manecillas.', text: 'Primero el segundero, luego la de horas y al final el minutero. Para poner el reloj en hora gira el minutero: el cañón resbala en su eje y el rodaje no se mueve.' },
      { name: 'Dale fuerza y un escape.', text: 'El muelle va dentro del barrilete. En el piñón de segundos cabe la rueda de escape del áncora de reposo: con un péndulo que tarda un segundo en cada ida, da una vuelta por minuto.' },
    ],
    buildMissing: 'Aquí no vienen las placas, los ejes, el poste, el muelle, el eje y la tapa del barrilete, el escape ni la carátula.',
    drawing: {
      label: `Dibujo de frente, sin las manecillas. Distancias entre ejes: del centro al barrilete ${n.barrelCentre}, a los segundos ${n.centreSeconds}, a la tercera ${n.centreThird} y al poste ${n.centrePost}; de la tercera a los segundos, ${n.thirdSeconds}`,
    },
    side: {
      label: `Dibujo de lado, con el frente del reloj hacia arriba. Detrás de una placa de ${n.plate}, de atrás hacia adelante: el barrilete, la rueda de centro, la rueda tercera y el piñón de segundos. Delante: el piñón de cañón, la rueda de minutos, la rueda de horas y las tres manecillas`,
      plate: `placa de ${n.plate}`, back: 'atrás', front: 'adelante',
    },
    shorts: n,
    partsHeading: 'Las piezas',
    unbuilt: 'Nadie ha hecho todavía estas piezas. Su movimiento está comprobado con cálculo, no en un taller.',
    jobs: {
      barrel: `La caja del muelle, con dientes por fuera. El muelle la empuja desde adentro y ella da una vuelta en ${n.barrelHours} horas.`,
      centre: `Da una vuelta cada hora. Atrás tiene un piñón de ${n.counts['barrel-centre'].leaves}, que recibe la fuerza del barrilete, y adelante una rueda de ${n.counts['centre-third'].teeth} dientes, que la pasa. Su eje cruza la placa y lleva el piñón de cañón.`,
      third: `Un piñón de ${n.counts['centre-third'].leaves} y una rueda de ${n.counts['third-seconds'].teeth} dientes. Está a un lado y no lleva ninguna manecilla. Sin ella harían falta cientos de dientes para pasar de una vuelta por hora a una por minuto.`,
      seconds: 'Da una vuelta cada minuto. En su asiento cabe la rueda de escape, que es la que marca el paso de todo lo demás.',
      cannon: 'Un tubo con dientes que aprieta el eje del centro. Gira con él y lleva el minutero. Cuando pones el reloj en hora, resbala.',
      minute: `Gira en un poste, a un lado. Es una rueda de ${n.counts['cannon-minute'].teeth} dientes y un piñón de ${n.counts['minute-hour'].leaves} en una sola pieza: recibe el paso del cañón y se lo da, más lento, a la rueda de horas.`,
      hour: `Tiene ${n.counts['minute-hour'].teeth} dientes. Gira libre sobre el piñón de cañón y da una vuelta en ${n.hourHours} horas. En su tubo se mete la manecilla de horas.`,
      'seconds-hand': 'Va en el eje de los segundos y pasa por detrás de las otras dos. Su cola ayuda a equilibrarla.',
      'minute-hand': 'Va en la punta del piñón de cañón. Sus dos caras planas no la dejan resbalar.',
      'hour-hand': 'Va apretada en el tubo de la rueda de horas, detrás del minutero.',
    },
    files: { step: 'para CAD', '3mf': 'para imprimir en 3D', stl: 'para imprimir en 3D' },
    filesHeading: 'Archivos',
    numbersHeading: 'Medidas',
    change: 'Para cambiar sus medidas, estas piezas estarán en Yantra4D, el configurador de los comunes. Todavía no se publican ahí.',
    historyHeading: 'De dónde viene',
    nextHeading: 'Lo que falta en la caja',
    nextIntro: (covered, all) => `De ${all} mecanismos en la lista, ${covered === 1 ? 'uno tiene' : `${covered} tienen`} su página. Éstos son los siguientes.`,
  }),
  en: (n) => ({
    title: 'Going train',
    description: 'How the force of the spring reaches the hands: turn the wheels yourself, follow each pair and take the files of the ten parts.',
    lead: 'The wheels that carry the force of the spring to the three hands. Turn them here, then make them, the size of a wall clock.',
    still: 'Seen from the front, one in front of another: the barrel at the bottom; the centre wheel in the middle; the third wheel at the right; the seconds pinion at the top. In front, three smaller wheels and three hands, which show eight minutes past ten.',
    frame: 'All ten parts in their frame, at the same scale',
    contact: 'points of contact',
    loose: { name: 'Out of place', text: 'This is how they stack, from the barrel to the minute hand. Put them together to see how they mesh.' },
    controls: {
      turn: 'One hour of the clock', hint: 'Drag to turn it', back: 'Previous pair', forward: 'Next pair',
      run: 'Let it run', stop: 'Stop', view: 'View', angle: 'Whole', near: 'Close up', apart: 'Apart',
    },
    take: 'Take the parts',
    beatHeading: 'One hour, five pairs',
    beatIntro: 'The force comes from the spring inside the barrel and goes from one pair to the next. In the first three the large wheel pushes: the pinion turns faster, with less force. In the last two the pinion pushes, and everything goes slower, down to the hour hand. Here an hour passes in a minute.',
    beatNote: 'The force goes towards the hands, but the pace comes back from the other end: with no escapement there, the train would run down at once. What the force has not reached yet is see-through here, so that you can see what is behind it. In truth all of it is solid.',
    stages: {
      whole: { name: 'The whole train', text: 'All the wheels turn at the same time. Go one step on to follow the force from one pair to the next.' },
      'barrel-centre': {
        name: 'Barrel to centre',
        text: `${n.counts['barrel-centre'].teeth} teeth push a pinion of ${n.counts['barrel-centre'].leaves}: the centre turns ${times(n, 'barrel-centre')} times for one of the barrel, once an hour.`,
      },
      'centre-third': {
        name: 'Centre to third',
        text: `The centre wheel has ${n.counts['centre-third'].teeth} teeth and pushes a pinion of ${n.counts['centre-third'].leaves}. The third wheel turns ${times(n, 'centre-third')} times an hour.`,
      },
      'third-seconds': {
        name: 'Third to seconds',
        text: `${n.counts['third-seconds'].teeth} teeth against ${n.counts['third-seconds'].leaves}: the seconds pinion turns ${times(n, 'centre-third') * times(n, 'third-seconds')} times an hour. The seconds hand turns with it.`,
      },
      'cannon-minute': {
        name: 'Centre to minutes',
        text: `The cannon turns with the centre and carries the minute hand. Its ${n.counts['cannon-minute'].leaves} teeth push ${n.counts['cannon-minute'].teeth}: ${times(n, 'cannon-minute')} times slower.`,
      },
      'minute-hour': {
        name: 'Minutes to hours',
        text: `${n.counts['minute-hour'].leaves} teeth push ${n.counts['minute-hour'].teeth}: ${times(n, 'minute-hour')} times slower. ${times(n, 'cannon-minute')} times ${times(n, 'minute-hour')} is ${n.hourHours}: once round in ${n.hourHours} hours.`,
      },
    },
    buildHeading: 'Put the train together',
    buildSteps: [
      { name: 'Make the ten parts.', text: `The wheels of the train are ${n.thickness} thick. The three that stand in front of the plate are ${n.thin}.` },
      { name: 'Drill both plates.', text: `From the centre: the barrel at ${n.barrelCentre}, the seconds at ${n.centreSeconds} and the third at ${n.centreThird}. From the third to the seconds there are ${n.thirdSeconds}. Those distances matter more than any other.` },
      { name: 'Set the post.', text: `It stands on the front plate only, ${n.centrePost} from the centre. It is ${n.postDia} thick, and the minute wheel turns on it.` },
      { name: 'Make the arbors.', text: `${n.barrelArbor} for the barrel, ${n.centreArbor} for the centre, ${n.thirdArbor} for the third and ${n.secondsArbor} for the seconds.` },
      { name: 'Put the train between the plates.', text: `Leave ${n.between} between them. Each part stands at the height that the side drawing shows, with ${n.air} of air between one wheel and the next.` },
      { name: 'Put the other three wheels in front.', text: 'The cannon pinion fits tight on the centre arbor. The hour wheel turns freely over it, and the minute wheel on its post.' },
      { name: 'Put on the hands.', text: 'First the seconds hand, then the hour hand and last the minute hand. To set the clock, turn the minute hand: the cannon slips on its arbor and the train stays still.' },
      { name: 'Give it force and an escapement.', text: 'The spring goes inside the barrel. The escape wheel of the dead-beat anchor fits on the seconds pinion: with a pendulum that takes one second each way, it goes round once a minute.' },
    ],
    buildMissing: 'The plates, the arbors, the post, the spring, the arbor and cover of the barrel, the escapement and the dial are not included.',
    drawing: {
      label: `Drawing from the front, without the hands. Distances between arbors: from the centre to the barrel ${n.barrelCentre}, to the seconds ${n.centreSeconds}, to the third ${n.centreThird} and to the post ${n.centrePost}; from the third to the seconds, ${n.thirdSeconds}`,
    },
    side: {
      label: `Drawing from the side, with the front of the clock at the top. Behind a ${n.plate} plate, from back to front: the barrel, the centre wheel, the third wheel and the seconds pinion. In front: the cannon pinion, the minute wheel, the hour wheel and the three hands`,
      plate: `${n.plate} plate`, back: 'back', front: 'front',
    },
    shorts: n,
    partsHeading: 'The parts',
    unbuilt: 'Nobody has made these parts yet. Their motion is proved by calculation, not in a workshop.',
    jobs: {
      barrel: `The box that holds the spring, with teeth round the outside. The spring pushes it from within and it goes round once in ${n.barrelHours} hours.`,
      centre: `It goes round once an hour. At the back is a pinion of ${n.counts['barrel-centre'].leaves}, which takes the force from the barrel, and at the front a wheel of ${n.counts['centre-third'].teeth} teeth, which passes it on. Its arbor goes through the plate and carries the cannon pinion.`,
      third: `A pinion of ${n.counts['centre-third'].leaves} and a wheel of ${n.counts['third-seconds'].teeth} teeth. It stands to one side and carries no hand. Without it, going from one turn an hour to one a minute would take hundreds of teeth.`,
      seconds: 'It goes round once a minute. The escape wheel fits on its seat, and that is what sets the pace for all the rest.',
      cannon: 'A tube with teeth that grips the centre arbor. It turns with it and carries the minute hand. When you set the clock, it slips.',
      minute: `It turns on a post, to one side. It is a wheel of ${n.counts['cannon-minute'].teeth} teeth and a pinion of ${n.counts['minute-hour'].leaves} in one piece: it takes the pace from the cannon and gives it, slower, to the hour wheel.`,
      hour: `It has ${n.counts['minute-hour'].teeth} teeth. It turns freely over the cannon pinion and goes round once in ${n.hourHours} hours. The hour hand fits on its tube.`,
      'seconds-hand': 'It goes on the seconds arbor and passes behind the other two. Its tail helps to balance it.',
      'minute-hand': 'It goes on the end of the cannon pinion. Its two flat sides keep it from slipping.',
      'hour-hand': 'It fits tight on the tube of the hour wheel, behind the minute hand.',
    },
    files: { step: 'for CAD', '3mf': 'for 3D printing', stl: 'for 3D printing' },
    filesHeading: 'Files',
    numbersHeading: 'Dimensions',
    change: 'To change their dimensions, these parts will be in Yantra4D, the configurator of the commons. They are not published there yet.',
    historyHeading: 'Where it comes from',
    nextHeading: 'Still missing from the box',
    nextIntro: (covered, all) => `Of the ${all} mechanisms on the list, ${covered === 1 ? 'one has' : `${covered} have`} a page. These come next.`,
  }),
}

export const GOING_TRAIN_HISTORY: readonly HistoryLine[] = [
  {
    es: 'Del mecanismo de Anticitera, una calculadora astronómica de la Grecia antigua, quedan 30 ruedas dentadas de bronce. No era un reloj, pero sus ruedas ya trabajaban en trenes.',
    en: 'Thirty bronze gearwheels survive of the Antikythera mechanism, an astronomical calculator of ancient Greece. It was not a clock, but its wheels already worked in trains.',
    source: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC7955085/',
    name: 'A Model of the Cosmos in the ancient Greek Antikythera Mechanism',
  },
  {
    es: 'En 1586, el landgrave Guillermo IV de Hesse-Kassel le escribió a Tycho Brahe sobre un reloj de Jost Bürgi que tenía minutero y también marcaba los segundos.',
    en: 'In 1586, Landgrave Wilhelm IV of Hesse-Kassel wrote to Tycho Brahe about a clock by Jost Bürgi that had a minute hand and also showed the seconds.',
    source: 'https://mathshistory.st-andrews.ac.uk/Biographies/Burgi/',
    name: 'Joost Bürgi, MacTutor History of Mathematics',
  },
  {
    es: 'Más de medio siglo después, un reloj de linterna que Thomas Knifton hizo en Londres, entre 1640 y 1662, todavía tiene una sola manecilla. Marca las horas y los cuartos.',
    en: 'More than fifty years later, a lantern clock that Thomas Knifton made in London, between 1640 and 1662, still has a single hand. It shows the hours and the quarters.',
    source: 'https://collection.sciencemuseumgroup.org.uk/objects/co426056/lantern-clock-by-knifton',
    name: 'Lantern clock by Knifton, Science Museum Group',
  },
  {
    es: 'En 1673, Christiaan Huygens publicó el rodaje de su reloj de péndulo. Una rueda da una vuelta cada hora y lleva el minutero en un tubo que se puede girar para ponerlo en hora. Otras dos parejas llevan la manecilla de horas, una vuelta cada 12.',
    en: 'In 1673, Christiaan Huygens published the train of his pendulum clock. One wheel goes round once an hour and carries the minute hand on a tube that can be turned to set it. Two more pairs carry the hour hand, once round in 12 hours.',
    source: 'https://www.17centurymaths.com/contents/huygens/horologiumpart1.pdf',
    name: 'Horologium Oscillatorium, Part One, translated by Ian Bruce',
  },
  {
    es: 'A Daniel Quare, relojero de Londres, se le atribuyó haber puesto el minutero y la manecilla de horas en un mismo centro. El dibujo de Huygens ya las muestra así.',
    en: 'Daniel Quare, a clockmaker in London, has been credited with putting the minute hand and the hour hand on one centre. The drawing by Huygens already shows them that way.',
    source: 'https://en.wikisource.org/wiki/Quare,_Daniel_(DNB00)',
    name: 'Quare, Daniel, Dictionary of National Biography',
  },
]

export const GOING_TRAIN_DOUBT = {
  es: 'Quién lo hizo primero no está claro, y esta página no lo da por resuelto.',
  en: 'Who did it first is not clear, and this page does not settle it.',
} as const
