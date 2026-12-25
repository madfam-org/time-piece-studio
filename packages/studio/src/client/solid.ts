import {
  BufferGeometry, Color, CylinderGeometry, DirectionalLight, Float32BufferAttribute, Group, HemisphereLight, MathUtils, Mesh, MeshBasicMaterial, MeshStandardMaterial, Path,
  PCFShadowMap, PerspectiveCamera, Scene, Shape, ShapeGeometry, SphereGeometry, Vector2, Vector3, WebGLRenderer,
} from 'three'
import { STLLoader } from 'three/addons/loaders/STLLoader.js'
import { toCreasedNormals } from 'three/addons/utils/BufferGeometryUtils.js'
import type { Angle } from '../mechanism-words.ts'
import { type Model, mostContacts, type PartId, type Placed } from '../models.ts'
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

const COLOURS: Readonly<Record<PartId, string>> = { wheel: '#ffd21f', anchor: '#ffffff', lever: '#ffffff', roller: '#6fe3b4' }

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
  const outline = document.querySelector(`#t-${id} path:not([class])`)?.getAttribute('d') ?? ''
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
}

/** A part from the same file a visitor takes away. Above its clear height, if it has one, it is drawn as clear plastic. */
async function solid({ id, at: [x, y], height }: Placed, slug: string, clear: number | undefined): Promise<Solid> {
  const address = `/parts/${slug}/${slug}.stl`
  const answer = await fetch(address)
  if (!answer.ok) throw new Error(`${address}: ${answer.status}`)
  const geometry: BufferGeometry = toCreasedNormals(new STLLoader().parse(await answer.arrayBuffer()), MathUtils.degToRad(25))
  geometry.computeBoundingBox()
  geometry.computeBoundingSphere()
  const plastic = new MeshStandardMaterial({ color: new Color(COLOURS[id]), roughness: 0.42, metalness: 0 })
  const turning = new Group()
  turning.position.set(x, y, height)
  const add = (shape: BufferGeometry): void => {
    const mesh = new Mesh(shape, plastic)
    mesh.castShadow = true
    mesh.receiveShadow = true
    turning.add(mesh)
  }
  if (clear === undefined) add(geometry)
  else {
    const [low, high] = cut(geometry, clear)
    add(low)
    add(lid(id, clear))
    turning.add(new Mesh(high, new MeshStandardMaterial({ color: new Color(COLOURS[id]), roughness: 0.25, metalness: 0, transparent: true, opacity: 0.34, depthWrite: false })))
  }
  return { turning, geometry }
}

/** The line each part comes off along, in dashes, as a kit's own drawing shows it. */
function axes(parts: readonly Placed[]): Group {
  const lines = new Group()
  const dash = new CylinderGeometry(0.45, 0.45, 3.4, 8).rotateX(Math.PI / 2)
  const ink = new MeshBasicMaterial({ color: '#ffffff' })
  for (const { at: [x, y], forward } of parts) {
    for (let z = -14; z <= forward + 16; z += 6) lines.add(new Mesh(dash, ink).translateX(x).translateY(y).translateZ(z))
  }
  return lines
}

interface Stand {
  readonly middle: Vector3
  readonly distance: number
}

/**
 * How near the camera can stand, in a direction, with whole parts in the picture and in its middle. What it must hold is
 * the circle that a round part goes through and the outline of one that rocks, wherever each is drawn. Near, it holds only
 * the top of the wheel.
 */
function standing(parts: readonly (readonly [Placed, Solid])[], low: number, near = false): (camera: PerspectiveCamera, eye: Vector3, apart: number) => Stand {
  const edges = parts.map(([{ id, at: [x, y], forward, round }, { geometry }]) => {
    const [radius, top] = [geometry.boundingSphere?.radius ?? 0, geometry.boundingBox?.max.z ?? 0]
    const corners = geometry.getAttribute('position')
    const edge = round
      ? Array.from({ length: 48 }, (_, i) => new Vector3(radius * Math.cos((i * Math.PI) / 24), radius * Math.sin((i * Math.PI) / 24), (i % 2) * top))
      : Array.from({ length: Math.ceil(corners.count / 3) }, (_, i) => new Vector3().fromBufferAttribute(corners, i * 3))
    const held = near && id === 'wheel' ? edge.filter((point) => point.y > radius * 0.6) : edge
    return { forward, edge: held.map((point) => point.add(new Vector3(x, y + low, 0))) }
  })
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

/** The mechanism in 3D. It draws only when something changed. */
export async function solidView(place: HTMLElement, model: Model, slugs: readonly string[], clear: Partial<Record<PartId, number>>, still: () => boolean): Promise<SolidView> {
  const renderer = new WebGLRenderer({ antialias: true, alpha: true, powerPreference: 'low-power' })
  const parts = await Promise.all(model.parts.map(async (placed, i) => [placed, await solid(placed, slugs[i] ?? '', clear[placed.id])] as const))
  renderer.shadowMap.enabled = true
  renderer.shadowMap.type = PCFShadowMap

  const scene = new Scene()
  const whole = new Group()
  const middle = (model.parts.at(-1)?.at[1] ?? 0) / 2
  whole.position.y = -middle
  // After the clear plastic, which would dull it.
  const touch = new MeshStandardMaterial({ color: '#ff5a36', roughness: 0.4, transparent: true })
  const contacts = Array.from({ length: mostContacts(model) }, () => Object.assign(new Mesh(new SphereGeometry(1.3, 20, 14), touch), { renderOrder: 1 }))
  const lines = axes(model.parts)
  whole.add(...parts.map(([, { turning }]) => turning), ...contacts, lines)
  const sun = new DirectionalLight('#ffffff', 2.6)
  sun.position.set(-60, 90, 130)
  sun.castShadow = true
  sun.shadow.mapSize.set(1024, 1024)
  const reach = 47 + middle
  Object.assign(sun.shadow.camera, { left: -reach, right: reach, top: reach, bottom: -reach, near: 20, far: 320 })
  sun.shadow.normalBias = 0.4
  scene.add(whole, sun, new HemisphereLight('#ffffff', '#5b7be0', 1.7))

  const camera = new PerspectiveCamera(22, 1, 50, 1200)
  const eye = ANGLES.angle.from.clone().normalize()
  let [apart, near] = [0, 0]
  const [all, upper] = [standing(parts, -middle), standing(parts, -middle, true)]
  let stood = ''
  let asked = 0
  let turning = 0
  let touching = 0

  const draw = (): void => {
    asked = 0
    const now = [eye.x, eye.y, apart, near, camera.aspect].join()
    if (now !== stood) {
      const { middle, distance } = all(camera, eye, apart)
      const closer = near > 0 ? upper(camera, eye, apart) : { middle, distance }
      const towards = middle.clone().lerp(closer.middle, near)
      camera.position.copy(eye).multiplyScalar(MathUtils.lerp(distance, closer.distance, near)).add(towards)
      camera.lookAt(towards)
    }
    stood = now
    for (const [{ height, forward }, { turning }] of parts) turning.position.z = height + forward * apart
    for (const [i, contact] of contacts.entries()) contact.visible = apart < 0.01 && i < touching
    lines.visible = apart >= 0.01
    renderer.render(scene, camera)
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
    show({ turns, contacts: at }) {
      for (const [i, [, { turning }]] of parts.entries()) turning.rotation.z = MathUtils.degToRad(turns[i] ?? 0)
      for (const [i, [x, y]] of at.entries()) contacts[i]?.position.set(x, y, 3)
      touching = at.length
      ask()
    },
    look(angle) {
      const to = ANGLES[angle]
      const [start, end] = [eye.clone(), to.from.clone().normalize()]
      const [open, close, begun] = [apart, near, performance.now()]
      const length = still() ? 1 : 520
      cancelAnimationFrame(turning)
      const step = (now: number): void => {
        const t = Math.min(1, Math.max(0, now - begun) / length)
        const eased = 1 - (1 - t) ** 4
        eye.lerpVectors(start, end, eased).normalize()
        apart = MathUtils.lerp(open, to.apart, eased)
        near = MathUtils.lerp(close, to.near, eased)
        ask()
        if (t < 1) turning = requestAnimationFrame(step)
      }
      turning = requestAnimationFrame(step)
    },
  }
}
