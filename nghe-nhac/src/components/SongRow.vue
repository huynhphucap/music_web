<script setup>
import AppIcon from './AppIcon.vue'
import CoverArt from './CoverArt.vue'
import EqBars from './EqBars.vue'
import { clock } from '../format.js'

defineProps({ song: Object, active: Boolean, playing: Boolean, liked: Boolean, drop: String })
const emit = defineEmits(['play', 'like', 'menu', 'drop'])
</script>

<template>
	<li :class="{ active, droppable: drop }">
		<button class="main" type="button" :aria-current="active || undefined" @click="emit('play')">
			<span class="art">
				<CoverArt :cover="song.cover" :name="song.title" :color="song.color" />
				<span class="veil"><EqBars v-if="active && playing" /><AppIcon v-else name="play" /></span>
			</span>
			<span class="names"><b>{{ song.title }}</b><span>{{ song.artist }}</span></span>
			<span class="license">{{ song.license }}</span>
			<span class="time">{{ song.yt ? '' : clock(song.duration ?? NaN) }}</span>
		</button>
		<button type="button" class="icon heart" :class="{ on: liked }" :aria-pressed="liked" :aria-label="`Yêu thích ${song.title}`" @click="emit('like')"><AppIcon name="heart" /></button>
		<button v-if="drop" type="button" class="icon" :aria-label="`${drop}: ${song.title}`" :title="drop" @click="emit('drop')"><AppIcon :name="song.own && drop === 'Xoá bài' ? 'trash' : 'close'" /></button>
		<button type="button" class="icon" :aria-label="`Tuỳ chọn cho ${song.title}`" @click="emit('menu')"><AppIcon name="more" /></button>
	</li>
</template>

<style scoped>
li { content-visibility: auto; contain-intrinsic-size: auto 64px; display: flex; align-items: center; border-radius: 10px; transition: background-color .2s; }
li:hover { background: var(--raise); }
.main { flex: 1; display: grid; grid-template-columns: 48px minmax(0, 1.4fr) minmax(0, 1fr) 44px; align-items: center; gap: 14px; padding: 8px; border: 0; background: none; color: inherit; font: inherit; text-align: start; cursor: pointer; }
.art { position: relative; --round: 6px; }
.veil { position: absolute; inset: 0; display: grid; place-items: center; border-radius: 6px; background: #0009; color: #fff; opacity: 0; transition: opacity .2s; }
.veil svg { width: 20px; }
li:hover .veil, .active .veil, .main:focus-visible .veil { opacity: 1; }
.names { display: grid; }
b { font-weight: 600; overflow-wrap: anywhere; }
.names span, .license, .time { font-size: 14px; color: var(--soft); }
.time { text-align: end; font-variant-numeric: tabular-nums; }
.active b, .active .veil { color: var(--tint); }
@container (max-width: 640px) {
	.main { grid-template-columns: 48px minmax(0, 1fr) 40px; gap: 12px; padding-inline: 4px; }
	.license { display: none; }
	.droppable .main { grid-template-columns: 48px minmax(0, 1fr); }
	.droppable .time { display: none; }
	.droppable .icon { width: 40px; }
}
</style>
