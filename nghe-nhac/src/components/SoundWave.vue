<script setup>
import { onBeforeUnmount, onMounted, ref, watch } from 'vue'
import { useLibrary } from '../composables/useLibrary.js'
import { animate, useMotion } from '../composables/useMotion.js'
import { usePlayer } from '../composables/usePlayer.js'
import { BANDS, level, loadWave } from '../wave.js'

const BARS = 30
const { files } = useLibrary()
const { current, playing, position } = usePlayer()
const { motion } = useMotion()
const canvas = ref(null)
const tall = new Float32Array(BARS)
let wave = null
let film

watch(() => playing.value && current.value.id, async id => {
	if (!id) return
	const song = current.value
	wave = null
	const got = await loadWave(song, files.get(song.id))
	if (current.value.id === song.id) wave = got
}, { immediate: true })

function draw(g, w, h) {
	const sec = position()
	const step = w / BARS
	const wide = Math.max(2, step * .56)
	g.fillStyle = getComputedStyle(canvas.value).color
	let moving = false
	for (let i = 0; i < BARS; i++) {
		// Tiếng trầm ở giữa, tiếng cao toả ra hai bên
		const band = Math.abs(i - (BARS - 1) / 2) / (BARS / 2) * (BANDS - 1)
		const b = Math.floor(band)
		const near = level(wave, sec, b)
		const goal = playing.value && motion.value ? near + (level(wave, sec, Math.min(BANDS - 1, b + 1)) - near) * (band - b) : 0
		tall[i] += (goal - tall[i]) * (goal > tall[i] ? .6 : .22)
		if (tall[i] > .004) moving = true
		const high = Math.max(3, Math.min(1, tall[i]) * h)
		g.beginPath()
		g.roundRect(i * step + (step - wide) / 2, (h - high) / 2, wide, high, wide / 2)
		g.fill()
	}
	return moving || (playing.value && motion.value)
}

onMounted(() => { film = animate(canvas.value, draw) })
onBeforeUnmount(() => film.end())
watch([playing, motion, current], () => film?.start(), { flush: 'post' })
</script>

<template><canvas ref="canvas" class="wave" aria-hidden="true" /></template>

<style scoped>
.wave { display: block; width: 100%; height: 56px; margin: 10px 0 4px; color: var(--tint); transition: color .6s; }
</style>
