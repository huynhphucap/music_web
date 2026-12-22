<script setup>
import AppIcon from './AppIcon.vue'
import CoverArt from './CoverArt.vue'

defineProps({ song: Object, active: Boolean, playing: Boolean })
defineEmits(['play'])
</script>

<template>
	<li>
		<button type="button" :class="{ active }" @click="$emit('play')">
			<span class="art">
				<CoverArt :cover="song.cover" :name="song.title" :color="song.color" />
				<span class="round tone" :style="{ '--c': song.color }"><AppIcon :name="active && playing ? 'pause' : 'play'" /></span>
			</span>
			<b>{{ song.title }}</b>
			<span class="by">{{ song.artist }}</span>
		</button>
	</li>
</template>

<style scoped>
button { display: block; width: 100%; padding: 0; border: 0; border-radius: 10px; background: none; color: inherit; font: inherit; text-align: start; cursor: pointer; }
.art { position: relative; display: block; overflow: hidden; border-radius: 10px; margin-bottom: 10px; }
.art :deep(.cover) { transition: transform .5s cubic-bezier(.2, .7, .2, 1); }
.round { position: absolute; right: 10px; bottom: 10px; opacity: 0; transform: translateY(10px); transition: opacity .25s, transform .25s; }
button:hover .round, button:focus-visible .round, .active .round { opacity: 1; transform: none; }
button:hover .art :deep(.cover) { transform: scale(1.05); }
b { display: block; font-weight: 600; line-height: 1.35; }
.active b { color: var(--tint); }
.by { font-size: 14px; color: var(--soft); }
</style>
