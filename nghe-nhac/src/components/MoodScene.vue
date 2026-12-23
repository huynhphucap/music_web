<script setup>
import { onBeforeUnmount, onMounted, ref, watch } from 'vue'
import { animate, useMotion } from '../composables/useMotion.js'

const props = defineProps({ kind: String })
const { motion } = useMotion()
const canvas = ref(null)
// Mỗi kiểu: số hạt trên 100.000 điểm ảnh, tốc độ ngang, tốc độ dọc (điểm ảnh/giây)
const KINDS = { rain: [34, -60, 520], snow: [22, 8, 34], star: [26, 0, 0], petal: [9, 26, 30], glow: [9, 5, -12] }
let bits = []
let film
let shape

function draw(g, w, h, dt, now) {
	const [many, vx, vy] = KINDS[props.kind]
	const count = Math.round(Math.min(110, Math.max(8, w * h / 1e5 * many)))
	if (shape !== props.kind + count) {
		shape = props.kind + count
		bits = Array.from({ length: count }, () => ({ x: Math.random(), y: Math.random(), z: .4 + Math.random() * .6, p: Math.random() * 6.28 }))
	}
	g.fillStyle = g.strokeStyle = '#fff'
	for (const b of bits) {
		b.x = (b.x + (vx * b.z + (props.kind === 'rain' ? 0 : Math.sin(now * .8 + b.p) * 10)) * dt / w + 1) % 1
		b.y = (b.y + vy * b.z * dt / h + 1) % 1
		const x = b.x * w
		const y = b.y * h
		g.beginPath()
		if (props.kind === 'rain') {
			g.globalAlpha = .34 * b.z
			g.lineWidth = 1.3
			g.moveTo(x, y)
			g.lineTo(x - 2.2 * b.z, y + 18 * b.z)
			g.stroke()
			continue
		}
		if (props.kind === 'petal') {
			g.globalAlpha = .4 * b.z
			g.ellipse(x, y, 6 * b.z, 3.2 * b.z, now * b.z + b.p, 0, 6.29)
		} else {
			const beat = .5 + .5 * Math.sin(now * (props.kind === 'star' ? 1.6 : .7) * b.z + b.p)
			g.globalAlpha = { snow: .7 * b.z, star: .15 + .75 * beat, glow: .05 + .13 * beat }[props.kind]
			g.arc(x, y, { snow: 2.6, star: 1.5, glow: 16 }[props.kind] * b.z, 0, 6.29)
		}
		g.fill()
	}
	g.globalAlpha = 1
	return motion.value // tắt hiệu ứng: giữ nguyên hình cuối, không vẽ tiếp
}

onMounted(() => { film = animate(canvas.value, draw) })
onBeforeUnmount(() => film.end())
watch([motion, () => props.kind], () => film?.start(), { flush: 'post' })
</script>

<template><canvas ref="canvas" class="scene" aria-hidden="true" /></template>

<style scoped>
.scene { position: absolute; inset: 0; width: 100%; height: 100%; pointer-events: none; }
</style>
