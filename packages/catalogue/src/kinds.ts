import type { MechanismId } from './mechanisms.ts'
import type { Named } from './words.ts'

/** A kind of watch or clock. It is a generic kind: never a maker's model. */
export interface Kind {
  readonly name: Named
  readonly worn: boolean
  /** The mechanisms that make it what it is. Empty where there is none: a sundial has no moving part. */
  readonly mechanisms: readonly MechanismId[]
}

const watch = (es: string, en: string, ...mechanisms: MechanismId[]): Kind => ({ name: { es, en }, worn: true, mechanisms })
const clock = (es: string, en: string, ...mechanisms: MechanismId[]): Kind => ({ name: { es, en }, worn: false, mechanisms })

export const KINDS = {
  'digital-watch': watch('Reloj digital de cuarzo', 'Digital quartz watch', 'quartz-crystal', 'divider', 'segments-lcd', 'battery'),
  'quartz-watch': watch('Reloj de cuarzo con manecillas', 'Quartz watch with hands', 'quartz-crystal', 'divider', 'stepping-motor', 'motion-work', 'hands', 'battery'),
  'hand-wound-watch': watch('Reloj mecánico de cuerda manual', 'Hand-wound mechanical watch', 'swiss-lever', 'balance', 'mainspring', 'going-train', 'motion-work', 'hands', 'hand-winding', 'hand-setting'),
  'automatic-watch': watch('Reloj mecánico automático', 'Automatic mechanical watch', 'swiss-lever', 'balance', 'mainspring', 'going-train', 'motion-work', 'hands', 'automatic-winding', 'hand-setting'),
  'dive-watch': watch('Reloj de buceo', 'Dive watch', 'bezel', 'case-seal', 'hands'),
  'field-watch': watch('Reloj de campo', 'Field watch', 'stop-seconds', 'shock-bearing', 'hands'),
  'pilot-watch': watch('Reloj de piloto', 'Pilot’s watch', 'bezel', 'stop-seconds', 'hands'),
  'dress-watch': watch('Reloj de vestir', 'Dress watch', 'hand-winding', 'hands'),
  'tuning-fork-watch': watch('Reloj de diapasón', 'Tuning-fork watch', 'tuning-fork', 'battery', 'hands'),
  'pocket-watch': watch('Reloj de bolsillo', 'Pocket watch', 'cylinder', 'swiss-lever', 'balance', 'mainspring'),
  'chronograph-watch': watch('Cronógrafo', 'Chronograph', 'chronograph'),
  'calendar-watch': watch('Reloj con calendario', 'Calendar watch', 'date', 'day-date', 'annual-calendar', 'perpetual-calendar', 'moon'),
  'travel-watch': watch('Reloj de viaje', 'Travel watch', 'time-zones'),
  'solar-watch': watch('Reloj solar de cuarzo', 'Solar quartz watch', 'solar', 'quartz-crystal', 'stepping-motor'),
  'kinetic-watch': watch('Reloj de cuarzo con rotor', 'Quartz watch with a rotor', 'rotor-generator', 'quartz-crystal', 'stepping-motor'),
  'radio-watch': watch('Reloj ajustado por radio', 'Radio-controlled watch', 'time-signal', 'quartz-crystal'),
  'electronic-brake-watch': watch('Reloj de muelle con regulador electrónico', 'Spring-driven watch with an electronic regulator', 'electronic-brake', 'mainspring', 'quartz-crystal'),
  'connected-watch': watch('Reloj conectado', 'Connected watch', 'computer', 'time-signal'),
  'skeleton-watch': watch('Reloj esqueleto', 'Skeleton watch', 'swiss-lever', 'going-train'),
  'grand-complication': watch('Gran complicación', 'Grand complication', 'perpetual-calendar', 'split-seconds', 'repeater'),

  'pendulum-clock': clock('Reloj de péndulo de precisión', 'Precision pendulum clock', 'dead-beat', 'pendulum', 'weight', 'going-train', 'compensation'),
  'long-case-clock': clock('Reloj de caja alta', 'Long-case clock', 'recoil', 'pendulum', 'weight', 'striking'),
  'tower-clock': clock('Reloj de torre', 'Tower clock', 'verge', 'gravity', 'pinwheel', 'weight', 'striking'),
  'lantern-clock': clock('Reloj de linterna', 'Lantern clock', 'verge', 'weight', 'striking'),
  'bracket-clock': clock('Reloj de mesa', 'Bracket clock', 'verge', 'recoil', 'pendulum', 'fusee', 'striking'),
  'carriage-clock': clock('Reloj de carruaje', 'Carriage clock', 'swiss-lever', 'balance', 'mainspring', 'striking'),
  'alarm-clock': clock('Despertador', 'Alarm clock', 'pin-pallet', 'mainspring', 'alarm'),
  'marine-chronometer': clock('Cronómetro marino', 'Marine chronometer', 'detent', 'fusee', 'gimbals', 'compensation'),
  'bedside-clock': clock('Reloj digital de buró', 'Digital bedside clock', 'segments-led', 'quartz-crystal', 'divider', 'alarm'),
  'mains-clock': clock('Reloj de corriente alterna', 'Mains clock', 'synchronous', 'hands'),
  'master-clock': clock('Reloj maestro', 'Master clock', 'master-slave', 'pendulum'),
  'atomic-clock': clock('Reloj atómico', 'Atomic clock', 'atomic', 'quartz-crystal'),
  'torsion-clock': clock('Reloj de torsión', 'Torsion clock', 'torsion', 'mainspring'),
  'mystery-clock': clock('Reloj misterioso', 'Mystery clock', 'mystery'),
  'flip-clock': clock('Reloj de láminas', 'Flip clock', 'flip', 'synchronous'),
  'nixie-clock': clock('Reloj nixie', 'Nixie clock', 'nixie', 'quartz-crystal', 'divider'),
  'cuckoo-clock': clock('Reloj cucú', 'Cuckoo clock', 'recoil', 'pendulum', 'weight', 'chimes'),
  sundial: clock('Reloj de sol', 'Sundial'),
  'water-clock': clock('Clepsidra', 'Water clock'),
  'sand-glass': clock('Reloj de arena', 'Sand glass'),
  'candle-clock': clock('Reloj de vela o de incienso', 'Candle or incense clock'),
} as const satisfies Record<string, Kind>
