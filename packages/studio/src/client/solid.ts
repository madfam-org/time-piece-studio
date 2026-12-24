import type { DeadBeat, DeadBeatMoment } from '@time-piece-studio/motion'
import {
  Color, CylinderGeometry, DirectionalLight, Group, HemisphereLight, MathUtils, Mesh, MeshBasicMaterial, MeshStandardMaterial, PCFShadowMap, PerspectiveCamera, Scene, SphereGeometry,
  Vector3, WebGLRenderer, type BufferGeometry,
} from 'three'
import { STLLoader } from 'three/addons/loaders/STLLoader.js'
import { toCreasedNormals } from 'three/addons/utils/BufferGeometryUtils.js'
import type { View } from './flat.ts'

export type Angle = 'angle' | 'front' | 'apart'

export interface SolidView extends View {
  readonly canvas: HTMLCanvasElement
  look(angle: Angle): void
}

/** Where the eye stands, as a direction from the middle of the pair, and how far the anchor is drawn from the wheel. */
const ANGLES: Readonly<Record<Angle, { readonly from: Vector3; readonly apart: number }>> = {
  angle: { from: new Vector3(-0.42, 0.2, 1), apart: 0 },
  front: { from: new Vector3(0, 0, 1), apart: 0 },
  apart: { from: new Vector3(-0.95, -0.3, 1), apart: 62 },
}

async function solid(address: string, colour: string): Promise<Mesh> {
  const answer = await fetch(address)
  if (!answer.ok) throw new Error(`${address}: ${answer.status}`)
  const geometry: BufferGeometry = toCreasedNormals(new STLLoader().parse(await answer.arrayBuffer()), MathUtils.degToRad(25))
  geometry.computeBoundingBox()
  geometry.computeBoundingSphere()
  const mesh = new Mesh(geometry, new MeshStandardMaterial({ color: new Color(colour), roughness: 0.42, metalness: 0 }))
  mesh.castShadow = true
  mesh.receiveShadow = true
  return mesh
}

/** The line each part comes off along, in dashes, as a kit's own drawing shows it. */
function axes(ends: readonly (readonly [height: number, end: number])[]): Group {
  const lines = new Group()
  const dash = new CylinderGeometry(0.45, 0.45, 3.4, 8).rotateX(Math.PI / 2)
  const ink = new MeshBasicMaterial({ color: '#ffffff' })
  for (const [y, end] of ends) {
    for (let z = -14; z <= end; z += 6) lines.add(new Mesh(dash, ink).translateY(y).translateZ(z))
  }
  return lines
}

/**
 * Puts the camera as near as it can stand, in a direction, with the whole pair in the picture and in its middle.
 * What it must hold is the circle of the teeth and the outline of the anchor, wherever the anchor is drawn.
 */
function standing(wheel: Mesh, anchor: Mesh, low: number): (camera: PerspectiveCamera, eye: Vector3, gap: number) => void {
  const radius = wheel.geometry.boundingSphere?.radius ?? 0
  const circle = Array.from({ length: 48 }, (_, i) => new Vector3(radius * Math.cos((i * Math.PI) / 24), radius * Math.sin((i * Math.PI) / 24) + low, (i % 2) * 3))
  const corners = anchor.geometry.getAttribute('position')
  const arms = Array.from({ length: Math.ceil(corners.count / 3) }, (_, i) => new Vector3().fromBufferAttribute(corners, i * 3).add(new Vector3(0, anchor.position.y + low, 0)))
  return (camera, eye, gap) => {
    const right = new Vector3().crossVectors(new Vector3(0, 1, 0), eye).normalize()
    const up = new Vector3().crossVectors(eye, right)
    const seen = [...circle, ...arms.map((arm) => arm.clone().setZ(arm.z + gap))].map((at) => [at.dot(right), at.dot(up), at.dot(eye)] as const)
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
    const middle = right.multiplyScalar(x).addScaledVector(up, y)
    camera.position.copy(eye).multiplyScalar(distance).add(middle)
    camera.lookAt(middle)
  }
}

/** The pair in 3D, from the same files a visitor takes away. It draws only when something changed. */
export async function solidView(place: HTMLElement, law: DeadBeat, still: () => boolean): Promise<SolidView> {
  const renderer = new WebGLRenderer({ antialias: true, alpha: true, powerPreference: 'low-power' })
  const [wheel, anchor] = await Promise.all([
    solid('/parts/escape-wheel/escape-wheel.stl', '#ffd21f'),
    solid('/parts/escapement-pallets/escapement-pallets.stl', '#ffffff'),
  ])
  renderer.shadowMap.enabled = true
  renderer.shadowMap.type = PCFShadowMap

  const scene = new Scene()
  const pair = new Group()
  pair.position.y = -law.centreDistance / 2
  anchor.position.set(0, law.centreDistance, -0.5)
  const contact = new Mesh(new SphereGeometry(1.3, 20, 14), new MeshStandardMaterial({ color: '#ff5a36', roughness: 0.4 }))
  const lines = axes([[0, 16], [law.centreDistance, ANGLES.apart.apart + 16]])
  pair.add(wheel, anchor, contact, lines)
  const sun = new DirectionalLight('#ffffff', 2.6)
  sun.position.set(-60, 90, 130)
  sun.castShadow = true
  sun.shadow.mapSize.set(1024, 1024)
  Object.assign(sun.shadow.camera, { left: -70, right: 70, top: 70, bottom: -70, near: 20, far: 320 })
  sun.shadow.normalBias = 0.4
  scene.add(pair, sun, new HemisphereLight('#ffffff', '#5b7be0', 1.7))

  const camera = new PerspectiveCamera(22, 1, 50, 1200)
  const eye = ANGLES.angle.from.clone().normalize()
  let gap = 0
  const stand = standing(wheel, anchor, pair.position.y)
  let stood = ''
  let asked = 0
  let turning = 0

  const draw = (): void => {
    asked = 0
    const place = [eye.x, eye.y, gap, camera.aspect].join()
    if (place !== stood) stand(camera, eye, gap)
    stood = place
    anchor.position.z = -0.5 + gap
    contact.visible = gap < 0.5
    lines.visible = !contact.visible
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
    show(moment: DeadBeatMoment) {
      wheel.rotation.z = MathUtils.degToRad(90 - moment.wheel)
      anchor.rotation.z = MathUtils.degToRad(moment.anchor)
      contact.position.set(moment.contact[0], moment.contact[1], 3)
      ask()
    },
    look(angle) {
      const { from, apart } = ANGLES[angle]
      const [start, end] = [eye.clone(), from.clone().normalize()]
      const [open, begun] = [gap, performance.now()]
      const length = still() ? 1 : 520
      cancelAnimationFrame(turning)
      const step = (now: number): void => {
        const t = Math.min(1, Math.max(0, now - begun) / length)
        const eased = 1 - (1 - t) ** 4
        eye.lerpVectors(start, end, eased).normalize()
        gap = open + (apart - open) * eased
        ask()
        if (t < 1) turning = requestAnimationFrame(step)
      }
      turning = requestAnimationFrame(step)
    },
  }
}
