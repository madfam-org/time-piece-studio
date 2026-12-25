import type { Language } from './language.ts'

export interface LandingWords {
  readonly title: string
  readonly description: string
  /** It says what a yellow lid means. The words hold for any number of mechanisms with a page. */
  readonly lead: string
  /** Of the open box: what is inside, and where its button leads. */
  readonly inside: string
  readonly open: string
  readonly openShort: string
  readonly how: string
  readonly turn: string
  readonly worn: string
  readonly standing: string
  /** How many of a clock's mechanisms have a page. What they are is said, and not written on every box. */
  readonly made: (made: number, all: number) => readonly [string, string]
  readonly none: string
  readonly noneText: string
  readonly contents: (made: number, all: number) => string
  /** Where the box that is open at the top of the page stood. */
  readonly pulled: string
  readonly close: string
  readonly useHeading: string
  readonly useSteps: readonly { readonly name: string; readonly text: string }[]
  readonly frame: string
  readonly listHeading: string
  readonly listIntro: (made: number, all: number) => string
  readonly legend: { readonly made: string; readonly next: string; readonly later: string }
}

export const LANDING_WORDS: Readonly<Record<Language, LandingWords>> = {
  es: {
    title: 'Todos los relojes, por dentro',
    description: 'Todos los tipos de reloj y los mecanismos que llevan dentro. Gira los que ya están hechos y llévate los archivos de sus piezas.',
    lead: 'Cada caja es un tipo de reloj. Ábrela y mira qué mecanismos lleva dentro. Las de tapa amarilla ya tienen uno que puedes girar.',
    inside: 'Arrastra la rueda: es lo que marca el tictac.',
    open: 'Abre el áncora de reposo',
    openShort: 'Abre el áncora',
    how: 'Cómo se hace',
    turn: 'Un vaivén del péndulo',
    worn: 'De pulsera y de bolsillo',
    standing: 'De pared, de mesa y de torre',
    made: (made, all) => [`${made} de ${all}`, all === 1 ? 'mecanismo' : 'mecanismos'],
    none: 'Sin mecanismo',
    noneText: 'Da la hora sin un mecanismo que girar.',
    contents: (made, all) => (all === 1
      ? `Este es su mecanismo. ${made === 1 ? 'Ya tiene página.' : 'Todavía no tiene página.'}`
      : `Estos son sus mecanismos. ${made === 0 ? 'Ninguno tiene página todavía.' : made === 1 ? 'El amarillo ya tiene página.' : 'Los amarillos ya tienen página.'}`),
    pulled: 'Está abierto, arriba',
    close: 'Cerrar la caja',
    useHeading: 'De la pantalla a tus manos',
    useSteps: [
      { name: 'Gíralo.', text: 'Arrastra el mecanismo o avanza paso a paso. Va tan despacio como tú quieras.' },
      { name: 'Mira qué pieza actúa.', text: 'Cada pieza tiene su número, y se enciende cuando le toca a ella.' },
      { name: 'Llévate las piezas.', text: 'Cada una viene con sus medidas y en tres archivos: STEP, 3MF y STL. Son abiertas: puedes hacerlas, cambiarlas y compartirlas.' },
    ],
    frame: 'Las dos piezas del áncora de reposo, a la misma escala',
    listHeading: 'Los mecanismos, uno por uno',
    listIntro: (made, all) => `De ${all}, ${made === 1 ? 'uno tiene' : `${made} tienen`} su página. Los demás ya tienen su lugar en la lista.`,
    legend: { made: 'con página', next: 'sigue', later: 'más adelante' },
  },
  en: {
    title: 'Every clock, from the inside',
    description: 'Every kind of watch and clock, and the mechanisms inside. Turn the ones that are ready and take the files of their parts.',
    lead: 'Each box is a kind of watch or clock. Open it to see the mechanisms inside. A yellow lid means you can already turn one of them.',
    inside: 'Drag the wheel: this is what makes the tick.',
    open: 'Open the dead-beat anchor',
    openShort: 'Open the anchor',
    how: 'How to make it',
    turn: 'One swing of the pendulum and back',
    worn: 'For the wrist and the pocket',
    standing: 'For the wall, the table and the tower',
    made: (made, all) => [`${made} of ${all}`, all === 1 ? 'mechanism' : 'mechanisms'],
    none: 'No mechanism',
    noneText: 'It tells the time with no mechanism to turn.',
    contents: (made, all) => (all === 1
      ? `This is its mechanism. ${made === 1 ? 'It has a page.' : 'It has no page yet.'}`
      : `These are its mechanisms. ${made === 0 ? 'None has a page yet.' : made === 1 ? 'The yellow one has a page.' : 'The yellow ones have a page.'}`),
    pulled: 'It is open, at the top',
    close: 'Close the box',
    useHeading: 'From the screen to your hands',
    useSteps: [
      { name: 'Turn it.', text: 'Drag the mechanism or go step by step. It moves as slowly as you like.' },
      { name: 'See which part acts.', text: 'Each part has a number, and it lights up when its turn comes.' },
      { name: 'Take the parts.', text: 'Each one comes with its dimensions and in three files: STEP, 3MF and STL. They are open: you can make them, change them and share them.' },
    ],
    frame: 'Both parts of the dead-beat anchor, at the same scale',
    listHeading: 'The mechanisms, one by one',
    listIntro: (made, all) => `Of ${all}, ${made === 1 ? 'one has' : `${made} have`} a page. The others already have their place on the list.`,
    legend: { made: 'has a page', next: 'next', later: 'later' },
  },
}
