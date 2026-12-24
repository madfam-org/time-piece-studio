import type { DeadBeat, DeadBeatMoment } from '@time-piece-studio/motion'
import {
  Color, DirectionalLight, Group, HemisphereLight, MathUtils, Mesh, MeshStandardMaterial, PCFShadowMap, PerspectiveCamera, Scene, SphereGeometry,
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
  apart: { from: new Vector3(-0.95, 0.42, 1), apart: 26 },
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
  // From the tip of the lowest tooth to the top of the anchor, with the middle of that at the middle of the view.
  const radius = wheel.geometry.boundingSphere?.radius ?? 0
  const top = law.centreDistance + (anchor.geometry.boundingBox?.max.y ?? 0)
  pair.position.y = (radius - top) / 2
  const tall = (radius + top) / 2
  anchor.position.set(0, law.centreDistance, -0.5)
  const contact = new Mesh(new SphereGeometry(1.3, 20, 14), new MeshStandardMaterial({ color: '#ff5a36', roughness: 0.4 }))
  pair.add(wheel, anchor, contact)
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
  let asked = 0
  let turning = 0

  const draw = (): void => {
    asked = 0
    // Far enough back for the whole height, and for the width of the wheel, with a little air around them.
    const half = Math.tan(MathUtils.degToRad(camera.fov / 2))
    const distance = Math.max((tall + 3) / half, (radius + 6) / (half * camera.aspect)) + 10
    camera.position.copy(eye).multiplyScalar(distance)
    camera.lookAt(0, 0, 0)
    anchor.position.z = -0.5 + gap
    contact.visible = gap < 0.5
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
