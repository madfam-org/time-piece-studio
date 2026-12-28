import type { Named, Slice } from './words.ts'

/** The groups, in the order a reader meets them: from what lets the time past to the case that holds it. */
export const GROUPS = {
  escapement: { es: 'Escapes', en: 'Escapements' },
  oscillator: { es: 'Lo que marca el compás', en: 'What keeps the beat' },
  power: { es: 'Fuerza', en: 'Power' },
  train: { es: 'Rodaje y puesta en hora', en: 'Trains and setting' },
  electric: { es: 'Eléctricos y electrónicos', en: 'Electric and electronic' },
  display: { es: 'Indicación', en: 'Display' },
  calendar: { es: 'Calendario y cielo', en: 'Calendar and sky' },
  timing: { es: 'Medir tiempos y husos', en: 'Timing and zones' },
  sound: { es: 'Sonido', en: 'Sound' },
  protection: { es: 'Contra la gravedad y los golpes', en: 'Against gravity and shock' },
  case: { es: 'La caja', en: 'The case' },
} as const satisfies Record<string, Named>

export type Group = keyof typeof GROUPS

export interface Mechanism {
  readonly group: Group
  readonly name: Named
  readonly slice: Slice
  /** The name of its page in the studio, which can be the page of more than one. Set in the change that adds the page, and not before. */
  readonly page?: string
}

const m = (group: Group, slice: Slice, es: string, en: string): Mechanism => ({ group, slice, name: { es, en } })

export const MECHANISMS = {
  'dead-beat': { ...m('escapement', 1, 'Áncora de reposo', 'Dead-beat anchor'), page: 'dead-beat' },
  'swiss-lever': { ...m('escapement', 1, 'Áncora suiza', 'Swiss lever'), page: 'swiss-lever' },
  recoil: m('escapement', 2, 'Áncora de retroceso', 'Recoil anchor'),
  verge: m('escapement', 2, 'Paletas, con foliot o con volante', 'Verge, with foliot or with balance'),
  cylinder: m('escapement', 3, 'Cilindro', 'Cylinder'),
  duplex: m('escapement', 3, 'Dúplex', 'Duplex'),
  'pin-pallet': m('escapement', 3, 'Áncora de clavijas', 'Pin-pallet lever'),
  detent: m('escapement', 3, 'Escape de cronómetro', 'Chronometer detent'),
  'co-axial': m('escapement', 3, 'Escape coaxial', 'Co-axial'),
  gravity: m('escapement', 4, 'Escape de gravedad', 'Gravity'),
  grasshopper: m('escapement', 4, 'Saltamontes', 'Grasshopper'),
  pinwheel: m('escapement', 4, 'Rueda de clavijas', 'Pinwheel'),

  pendulum: m('oscillator', 1, 'Péndulo', 'Pendulum'),
  balance: m('oscillator', 1, 'Volante y espiral', 'Balance and hairspring'),
  'quartz-crystal': m('oscillator', 1, 'Cristal de cuarzo', 'Quartz crystal'),
  'tuning-fork': m('oscillator', 2, 'Diapasón', 'Tuning fork'),
  compensation: m('oscillator', 3, 'Compensación de la temperatura', 'Temperature compensation'),
  torsion: m('oscillator', 3, 'Péndulo de torsión', 'Torsion pendulum'),
  atomic: m('oscillator', 3, 'Resonancia atómica', 'Atomic resonance'),

  mainspring: m('power', 1, 'Muelle real y barrilete', 'Mainspring and barrel'),
  battery: m('power', 1, 'Pila', 'Battery'),
  weight: m('power', 2, 'Pesa y cuerda', 'Weight and cord'),
  'hand-winding': m('power', 2, 'Cuerda manual: corona, tija y piñón corredizo', 'Hand winding: crown, stem and sliding pinion'),
  'automatic-winding': m('power', 2, 'Cuerda automática: rotor e inversores', 'Automatic winding: rotor and reversers'),
  fusee: m('power', 3, 'Caracol y cadena', 'Fusee and chain'),
  solar: m('power', 3, 'Celda solar y acumulador', 'Solar cell and store'),
  'rotor-generator': m('power', 3, 'Rotor que genera electricidad', 'Rotor that makes electricity'),
  'constant-force': m('power', 4, 'Fuerza constante', 'Remontoire and constant force'),
  'air-powered': m('power', 4, 'Cambios de temperatura o de presión del aire', 'Changes of air temperature or pressure'),

  'going-train': { ...m('train', 1, 'Rodaje', 'Going train'), page: 'going-train' },
  // It turns in front of the going train, on the same page.
  'motion-work': { ...m('train', 1, 'Minutería', 'Motion work'), page: 'going-train' },
  'hand-setting': m('train', 2, 'Puesta en hora', 'Hand setting'),
  'stop-seconds': m('train', 2, 'Parada del segundero', 'Stop-seconds'),

  'stepping-motor': m('electric', 1, 'Motor paso a paso', 'Stepping motor'),
  divider: m('electric', 1, 'División de la frecuencia', 'Counting down from the crystal'),
  'electric-balance': m('electric', 3, 'Volante eléctrico con contactos', 'Electric balance with contacts'),
  synchronous: m('electric', 3, 'Motor síncrono', 'Synchronous motor'),
  'master-slave': m('electric', 3, 'Reloj maestro y relojes secundarios', 'Master and secondary clocks'),
  'time-signal': m('electric', 3, 'Hora por radio, satélite o teléfono', 'Time by radio, satellite or phone'),
  'electronic-brake': m('electric', 3, 'Muelle real con freno electrónico', 'Mainspring with an electronic brake'),
  computer: m('electric', 3, 'Computadora de uso general', 'General computer'),

  hands: m('display', 1, 'Manecillas y carátula', 'Hands and dial'),
  'segments-lcd': m('display', 1, 'Siete segmentos de cristal líquido', 'Seven segments, liquid crystal'),
  'segments-led': m('display', 2, 'Siete segmentos que emiten luz', 'Seven segments, light-emitting'),
  'jumping-hours': m('display', 3, 'Horas saltantes', 'Jumping hours'),
  retrograde: m('display', 3, 'Manecilla retrógrada', 'Retrograde hand'),
  regulator: m('display', 3, 'Carátula de regulador', 'Regulator dial'),
  flip: m('display', 4, 'Láminas que caen', 'Flip leaves'),
  nixie: m('display', 4, 'Tubos nixie', 'Nixie tubes'),
  mystery: m('display', 4, 'Manecillas que parecen flotar', 'Hands that seem to float'),

  date: m('calendar', 2, 'Fecha y su cambio rápido', 'Date, and setting it quickly'),
  moon: m('calendar', 2, 'Fases de la luna', 'Moon phase'),
  'day-date': m('calendar', 3, 'Día y fecha; fecha grande', 'Day and date; big date'),
  'annual-calendar': m('calendar', 3, 'Calendario anual', 'Annual calendar'),
  'perpetual-calendar': m('calendar', 3, 'Calendario perpetuo', 'Perpetual calendar'),
  'equation-of-time': m('calendar', 4, 'Ecuación del tiempo', 'Equation of time'),
  sky: m('calendar', 4, 'Mareas, estrellas, salida y puesta del sol', 'Tides, stars, sunrise and sunset'),

  bezel: m('timing', 2, 'Bisel giratorio, regla de cálculo y taquímetro', 'Rotating bezel, slide rule and tachymeter'),
  chronograph: m('timing', 3, 'Cronógrafo, de rueda de pilares o de levas', 'Chronograph, with column wheel or cam'),
  'time-zones': m('timing', 3, 'Segundo huso y hora mundial', 'Second time zone and world time'),
  'split-seconds': m('timing', 4, 'Retorno inmediato y doble segundero', 'Flyback and split seconds'),

  alarm: m('sound', 3, 'Despertador', 'Alarm'),
  striking: m('sound', 3, 'Sonería: rueda contadera, o cremallera y caracol', 'Striking: count wheel, or rack and snail'),
  chimes: m('sound', 4, 'Carillón, cucú y música', 'Chimes, cuckoo and music'),
  repeater: m('sound', 4, 'Repetición de cuartos y de minutos', 'Quarter and minute repeater'),

  'shock-bearing': m('protection', 2, 'Cojinete contra golpes', 'Shock-protected bearing'),
  tourbillon: m('protection', 3, 'Torbellino', 'Tourbillon'),
  carousel: m('protection', 4, 'Carrusel y torbellinos de varios ejes', 'Carousel, and tourbillons on several axes'),
  gimbals: m('protection', 3, 'Suspensión cardán', 'Gimbals'),

  'case-seal': m('case', 2, 'Tapas, corona roscada y juntas', 'Case backs, screw-down crown and gaskets'),
  'helium-valve': m('case', 3, 'Presión, profundidad y válvula de helio', 'Pressure, depth and the helium valve'),
} as const satisfies Record<string, Mechanism>

export type MechanismId = keyof typeof MECHANISMS
