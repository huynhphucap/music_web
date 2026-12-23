import { ref, watch } from 'vue'
import { recall, remember } from '../db.js'

const calm = matchMedia('(prefers-reduced-motion: reduce)')
const motion = ref(recall('motion', !calm.matches)) // người dùng chọn thì theo người dùng, không thì theo máy
watch(motion, v => remember('motion', v))

// Vẽ khoảng 30 hình mỗi giây, chỉ khi canvas thật sự hiện trên màn hình
export function animate(canvas, draw) {
	let frame = 0
	let last = 0
	let seen = false
	const g = canvas.getContext('2d')
	const loop = now => {
		frame = requestAnimationFrame(loop)
		if (now - last < 30) return
		const dt = Math.min(.1, (now - last) / 1000)
		last = now
		const w = canvas.clientWidth
		const h = canvas.clientHeight
		if (!w || !h) return
		const dpr = Math.min(2, devicePixelRatio)
		if (canvas.width !== Math.round(w * dpr) || canvas.height !== Math.round(h * dpr)) {
			canvas.width = Math.round(w * dpr)
			canvas.height = Math.round(h * dpr)
		}
		g.setTransform(dpr, 0, 0, dpr, 0, 0)
		g.clearRect(0, 0, w, h)
		if (draw(g, w, h, dt, now / 1000) === false) stop()
	}
	const stop = () => { cancelAnimationFrame(frame); frame = 0 }
	const start = () => { if (!frame && seen) frame = requestAnimationFrame(loop) }
	const eye = new IntersectionObserver(([e]) => { seen = e.isIntersecting; seen ? start() : stop() })
	eye.observe(canvas)
	return { start, end() { stop(); eye.disconnect() } }
}

export const useMotion = () => ({ motion })
