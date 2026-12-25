import {
  Box3, BufferGeometry, Color, CylinderGeometry, DirectionalLight, Float32BufferAttribute, Group, HemisphereLight, MathUtils, Mesh, MeshBasicMaterial, MeshStandardMaterial, Path,
  PCFShadowMap, PerspectiveCamera, Scene, Shape, ShapeGeometry, SphereGeometry, Vector2, Vector3, WebGLRenderer,
} from 'three'
import { STLLoader } from 'three/addons/loaders/STLLoader.js'
import { toCreasedNormals } from 'three/addons/utils/BufferGeometryUtils.js'
import type { Angle } from '../mechanism-words.ts'
import { type Clear, type Model, mostContacts, type PartId, type Placed } from '../models.ts'
import type { View } from './flat.ts'

export interface SolidView extends View {
  readonly canvas: HTMLCanvasElement
  look(angle: Angle): void
}

/**
 * Where the eye stands, as a direction from the middle of the mechanism; how far the parts are drawn from each other,
 * from none to all the way; and whether it comes near, to what stands above the wheel.
 */
const ANGLES: Readonly<Record<Angle, { readonly from: Vector3; readonly apart: number; readonly near: number }>> = {
  angle: { from: new Vector3(-0.42, 0.2, 1), apart: 0, near: 0 },
  front: { from: new Vector3(0, 0, 1), apart: 0, near: 0 },
  near: { from: new Vector3(0, 0, 1), apart: 0, near: 1 },
  apart: { from: new Vector3(-0.95, -0.3, 1), apart: 1, near: 0 },
}

const [YELLOW, WHITE, MINT, PINK] = ['#ffd21f', '#ffffff', '#6fe3b4', '#ffa3d1']
/** In a train, a colour is a speed: white goes with the minute hand, mint with the seconds hand and pink with the hour hand. */
const COLOURS: Readonly<Record<PartId, string>> = {
  wheel: YELLOW, anchor: WHITE, lever: WHITE, roller: MINT,
  barrel: YELLOW, centre: WHITE, third: YELLOW, seconds: MINT, cannon: WHITE, minute: YELLOW, hour: PINK, 'seconds-hand': MINT, 'minute-hand': WHITE, 'hour-hand': PINK,
}

/** How much of its colour a part keeps while the force has not come to it. From near it is gone: it would stand between the eye and what meets. */
const WAITING = 0.16

/** The triangles of a part up to a height, and those above it. */
function cut(geometry: BufferGeometry, height: number): readonly [BufferGeometry, BufferGeometry] {
  const [position, normal] = [geometry.getAttribute('position'), geometry.getAttribute('normal')]
  const halves = [0, 1].map(() => ({ position: [] as number[], normal: [] as number[] }))
  for (let i = 0; i < position.count; i += 3) {
    const half = halves[[0, 1, 2].every((corner) => position.getZ(i + corner) > height - 0.01) ? 1 : 0]
    for (let at = i; at < i + 3; at++) {
      half?.position.push(position.getX(at), position.getY(at), position.getZ(at))
      half?.normal.push(normal.getX(at), normal.getY(at), normal.getZ(at))
    }
  }
  const [low, high] = halves.map((half) => new BufferGeometry()
    .setAttribute('position', new Float32BufferAttribute(half.position, 3)).setAttribute('normal', new Float32BufferAttribute(half.normal, 3)))
  if (low === undefined || high === undefined) throw new Error('nothing was cut')
  return [low, high]
}

/** The face that a cut leaves open, from the outline that the drawing on the page has of the part just below it. */
function lid(id: PartId, height: number): BufferGeometry {
  const outline = document.querySelector(`path[data-of="${id}"][data-to="${height}"]`)?.getAttribute('d') ?? ''
  const loops = outline.split('Z').map((loop) => [...loop.matchAll(/(-?[\d.]+) (-?[\d.]+)/g)].map(([, x, y]) => new Vector2(Number(x), -Number(y)))).filter(({ length }) => length > 2)
  const holds = (loop: Vector2[], { x, y }: Vector2): boolean => loop.reduce((inside, a, i) => {
    const b = loop[(i + 1) % loop.length] ?? a
    return (a.y > y) !== (b.y > y) && x < ((b.x - a.x) * (y - a.y)) / (b.y - a.y) + a.x ? !inside : inside
  }, false)
  const around = loops.map((loop) => loops.filter((other) => other !== loop && holds(other, loop[0] ?? new Vector2())))
  const shapes = loops.flatMap((loop, i) => {
    if ((around[i]?.length ?? 0) % 2 === 1) return []
    const shape = new Shape(loop)
    shape.holes.push(...loops.filter((_, j) => around[j]?.includes(loop) && around[j].length === (around[i]?.length ?? 0) + 1).map((hole) => new Path(hole)))
    return [shape]
  })
  return new ShapeGeometry(shapes).translate(0, 0, height)
}

interface Solid {
  readonly turning: Group
  readonly geometry: BufferGeometry
  /** What the whole part is made of while it waits. */
  readonly waiting: MeshStandardMaterial
  /** Draws all of the part in clear plastic, or what stands above its cut, or none of it. */
  clear(what: Clear | undefined): void
}

/** A part from the same file a visitor takes away, with what stands above its cut, if it has one, in a piece of its own. */
async function solid({ id, at: [x, y], height }: Placed, slug: string, cutAt: number | undefined): Promise<Solid> {
  const address = `/parts/${slug}/${slug}.stl`
  const answer = await fetch(address)
  if (!answer.ok) throw new Error(`${address}: ${answer.status}`)
  const geometry: BufferGeometry = toCreasedNormals(new STLLoader().parse(await answer.arrayBuffer()), MathUtils.degToRad(25))
  geometry.computeBoundingBox()
  geometry.computeBoundingSphere()
  const colour = new Color(COLOURS[id])
  const plastic = new MeshStandardMaterial({ color: colour, roughness: 0.42, metalness: 0 })
  const clearPlastic = (opacity: number): MeshStandardMaterial => new MeshStandardMaterial({ color: colour, roughness: 0.25, metalness: 0, transparent: true, opacity, depthWrite: false })
  // A window over what meets is a little thicker than a whole part that waits: several of those stand one before another.
  const [over, waiting] = [clearPlastic(0.34), clearPlastic(WAITING)]
  const turning = new Group()
  turning.position.set(x, y, height)
  const add = (shape: BufferGeometry): Mesh<BufferGeometry, MeshStandardMaterial> => {
    const mesh = new Mesh(shape, plastic)
    turning.add(mesh)
    return mesh
  }
  const [low, high] = cutAt === undefined ? [geometry, null] : cut(geometry, cutAt)
  const [lower, upper, open] = [add(low), high && add(high), cutAt === undefined ? null : add(lid(id, cutAt))]
  const wear = (mesh: Mesh<BufferGeometry, MeshStandardMaterial>, material: MeshStandardMaterial): void => {
    mesh.material = material
    mesh.castShadow = mesh.receiveShadow = material === plastic
  }
  return {
    turning, geometry, waiting,
    clear(what) {
      wear(lower, what === 'all' ? waiting : plastic)
      if (upper !== null) wear(upper, what === 'all' ? waiting : what === 'top' ? over : plastic)
      if (open === null) return
      wear(open, plastic)
      open.visible = what === 'top'
    },
  }
}

/** The line each part comes off along, in dashes, as a kit's own drawing shows it. */
function axes(parts: readonly Placed[]): Group {
  const lines = new Group()
  const dash = new CylinderGeometry(0.45, 0.45, 3.4, 8).rotateX(Math.PI / 2)
  const ink = new MeshBasicMaterial({ color: '#ffffff' })
  // One line for each arbor, as far as the last part on it.
  const arbors = new Map<string, number>()
  for (const { at, height, forward } of parts) arbors.set(at.join(), Math.max(arbors.get(at.join()) ?? 0, height + forward))
  for (const [at, end] of arbors) {
    const [x = 0, y = 0] = at.split(',').map(Number)
    for (let z = -14; z <= end + 16; z += 6) lines.add(new Mesh(dash, ink).translateX(x).translateY(y).translateZ(z))
  }
  return lines
}

interface Stand {
  readonly middle: Vector3
  readonly distance: number
}

/** What the camera must hold: points in their places, each with how far it is drawn forward when the parts are apart. */
type Held = readonly { readonly forward: number; readonly edge: readonly Vector3[] }[]

const circle = (radius: number, z: (i: number) => number): Vector3[] =>
  Array.from({ length: 48 }, (_, i) => new Vector3(radius * Math.cos((i * Math.PI) / 24), radius * Math.sin((i * Math.PI) / 24), z(i)))

/**
 * Of each part, the circle that a round one goes through and the outline of one that rocks. Near, of the wheel only its top.
 */
const held = (parts: readonly (readonly [Placed, Solid])[], low: number, near = false): Held => parts.map(([{ id, at: [x, y], height, forward, round }, { geometry }]) => {
  const corners = geometry.getAttribute('position')
  const { min, max } = geometry.boundingBox ?? new Box3()
  const all = (step: number): Vector3[] => Array.from({ length: Math.ceil(corners.count / step) }, (_, i) => new Vector3().fromBufferAttribute(corners, i * step))
  const radius = round ? Math.max(...all(1).map((point) => Math.hypot(point.x, point.y))) : 0
  const edge = round ? circle(radius, (i) => (i % 2 === 0 ? min.z : max.z)) : all(3)
  const kept = near && id === 'wheel' ? edge.filter((point) => point.y > radius * 0.6) : edge
  return { forward, edge: kept.map((point) => point.add(new Vector3(x, y + low, height))) }
})

/** How near the camera can stand, in a direction, with all it must hold in the picture and in its middle. */
function standing(edges: Held): (camera: PerspectiveCamera, eye: Vector3, apart: number) => Stand {
  return (camera, eye, apart) => {
    const right = new Vector3().crossVectors(new Vector3(0, 1, 0), eye).normalize()
    const up = new Vector3().crossVectors(eye, right)
    const seen = edges.flatMap(({ forward, edge }) => edge.map((point) => [point.dot(right) + forward * apart * right.z, point.dot(up) + forward * apart * up.z, point.dot(eye) + forward * apart * eye.z] as const))
    const tall = Math.tan(MathUtils.degToRad(camera.fov / 2)) * 0.95
    let [x, y, distance] = [0, 0, 300]
    for (let i = 0; i < 8; i++) {
      const across = seen.map((at) => (at[0] - x) / (distance - at[2]))
      const along = seen.map((at) => (at[1] - y) / (distance - at[2]))
      const [left, most, bottom, top] = [Math.min(...across), Math.max(...across), Math.min(...along), Math.max(...along)]
      x += ((left + most) / 2) * distance
      y += ((bottom + top) / 2) * distance
      distance *= Math.max((most - left) / 2 / (tall * camera.aspect), (top - bottom) / 2 / tall)
    }
    return { middle: right.multiplyScalar(x).addScaledVector(up, y), distance }
  }
}

/** A change that takes half a second and slows to its end, or happens at once for whoever asked for less motion. A new one takes the place of the last. */
function change(still: () => boolean): (step: (part: number) => void) => void {
  let asked = 0
  return (step) => {
    cancelAnimationFrame(asked)
    const [begun, length] = [performance.now(), still() ? 1 : 520]
    const tick = (now: number): void => {
      const part = Math.min(1, Math.max(0, now - begun) / length)
      step(1 - (1 - part) ** 4)
      if (part < 1) asked = requestAnimationFrame(tick)
    }
    asked = requestAnimationFrame(tick)
  }
}

/** The mechanism in 3D. It draws only when something changed. */
export async function solidView(
  place: HTMLElement, model: Model, slugs: readonly string[], cuts: Partial<Record<PartId, number>>, still: () => boolean,
  tagged: (id: PartId, across: number, down: number) => void,
): Promise<SolidView> {
  const renderer = new WebGLRenderer({ antialias: true, alpha: true, powerPreference: 'low-power' })
  const parts = await Promise.all(model.parts.map(async (placed, i) => [placed, await solid(placed, slugs[i] ?? '', cuts[placed.id])] as const))
  renderer.shadowMap.enabled = true
  renderer.shadowMap.type = PCFShadowMap

  const scene = new Scene()
  const whole = new Group()
  const arbors = model.parts.map(({ at }) => at[1])
  const [middle, spread] = [(Math.min(...arbors) + Math.max(...arbors)) / 2, (Math.max(...arbors) - Math.min(...arbors)) / 2]
  whole.position.y = -middle
  // After the clear plastic, which would dull it.
  const touch = new MeshStandardMaterial({ color: '#ff5a36', roughness: 0.4, transparent: true })
  const contacts = Array.from({ length: mostContacts(model) }, () => Object.assign(new Mesh(new SphereGeometry(1.3, 20, 14), touch), { renderOrder: 1 }))
  const lines = axes(model.parts)
  whole.add(...parts.map(([, { turning }]) => turning), ...contacts, lines)
  const sun = new DirectionalLight('#ffffff', 2.6)
  sun.position.set(-150, 225, 325)
  sun.castShadow = true
  sun.shadow.mapSize.set(1024, 1024)
  const reach = 47 + spread
  Object.assign(sun.shadow.camera, { left: -reach, right: reach, top: reach, bottom: -reach, near: 20, far: 700 })
  sun.shadow.normalBias = 0.4
  // In a train nearly every part stands in the shade of another, and a dark yellow is not the yellow of the kit.
  if (model.near !== undefined) sun.shadow.intensity = 0.5
  scene.add(whole, sun, new HemisphereLight('#ffffff', '#5b7be0', 1.7))

  const camera = new PerspectiveCamera(22, 1, 10, 1200)
  const eye = ANGLES.angle.from.clone().normalize()
  let [apart, near] = [0, 0]
  const [turn, follow] = [change(still), change(still)]
  const all = standing(held(parts, -middle))
  /** What the view from near holds: what stands above the wheel, or a place of each stage's own. */
  const above = model.near === undefined ? standing(held(parts, -middle, true)) : null
  const focus = { x: 0, y: 0, z: 0, round: 1 }
  const nearer = (): Stand => {
    if (above !== null) return above(camera, eye, apart)
    const at = new Vector3(focus.x, focus.y - middle, focus.z)
    return standing([{ forward: 0, edge: circle(focus.round, () => 0).map((point) => point.add(at)) }])(camera, eye, 0)
  }
  let stage = ''
  let loose = false
  let stood = ''
  let asked = 0
  let touching = 0

  /** What is clear at this stage. Apart, the force goes nowhere, and every part of a train is as solid as it is. */
  const wear = (): void => {
    for (const [{ id }, { clear }] of parts) clear(model.clear === undefined ? (cuts[id] === undefined ? undefined : 'top') : loose ? undefined : model.clear[stage]?.[id])
  }

  const draw = (): void => {
    asked = 0
    const now = [eye.x, eye.y, apart, near, camera.aspect, ...Object.values(focus)].join()
    if (now !== stood) {
      const { middle, distance } = all(camera, eye, apart)
      const closer = near > 0 ? nearer() : { middle, distance }
      const towards = middle.clone().lerp(closer.middle, near)
      camera.position.copy(eye).multiplyScalar(MathUtils.lerp(distance, closer.distance, near)).add(towards)
      camera.lookAt(towards)
    }
    stood = now
    for (const [{ height, forward }, { turning, waiting }] of parts) {
      turning.position.z = height + forward * apart
      waiting.opacity = WAITING * (1 - near)
    }
    for (const [i, contact] of contacts.entries()) contact.visible = apart < 0.01 && i < touching
    lines.visible = apart >= 0.01
    renderer.render(scene, camera)
    if (apart === 0) return
    for (const [{ id, at: [x, y], height, forward, tag }] of parts) {
      if (tag === undefined) continue
      const seen = new Vector3(x + tag[0], y + tag[1] - middle, height + forward * apart).project(camera)
      tagged(id, (seen.x + 1) * 50, (1 - seen.y) * 50)
    }
  }
  const ask = (): void => {
    asked ||= requestAnimationFrame(draw)
  }
  const fit = (): void => {
    const { clientWidth: width, clientHeight: height } = place
    if (width === 0 || height === 0) return
    renderer.setPixelRatio(Math.min(devicePixelRatio, 2))
    renderer.setSize(width, height, false)
    camera.aspect = width / height
    camera.updateProjectionMatrix()
    draw()
  }

  new ResizeObserver(fit).observe(place)
  renderer.domElement.addEventListener('webglcontextrestored', ask)
  fit()

  return {
    canvas: renderer.domElement,
    show({ stage: now, turns, contacts: at }) {
      for (const [i, [, { turning }]] of parts.entries()) turning.rotation.z = MathUtils.degToRad(turns[i] ?? 0)
      for (const [i, touch] of at.entries()) contacts[i]?.position.set(...touch)
      touching = at.length
      ask()
      if (now === stage) return
      stage = now
      wear()
      const to = model.near?.[now]
      if (to !== undefined) {
        const [from, end] = [{ ...focus }, { x: to.at[0], y: to.at[1], z: to.at[2], round: to.round }]
        // From near, the eye goes along with the force. From further away nobody sees it move.
        if (near === 0) Object.assign(focus, end)
        else follow((part) => {
          for (const one of ['x', 'y', 'z', 'round'] as const) focus[one] = MathUtils.lerp(from[one], end[one], part)
          ask()
        })
      }
    },
    look(angle) {
      const to = ANGLES[angle]
      loose = to.apart > 0
      wear()
      const [start, end] = [eye.clone(), (loose && model.aside !== undefined ? new Vector3(...model.aside) : to.from.clone()).normalize()]
      const [open, close] = [apart, near]
      turn((part) => {
        eye.lerpVectors(start, end, part).normalize()
        apart = MathUtils.lerp(open, to.apart, part)
        near = MathUtils.lerp(close, to.near, part)
        ask()
      })
    },
  }
}
