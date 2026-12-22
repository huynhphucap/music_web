<script setup>
import { computed } from 'vue'
import AppIcon from './AppIcon.vue'
import CoverArt from './CoverArt.vue'
import SeekBar from './SeekBar.vue'
import TransportKeys from './TransportKeys.vue'
import { usePlayer } from '../composables/usePlayer.js'

defineEmits(['open'])
const { current, playing, time, duration, volume, direction, toggle, next } = usePlayer()
const done = computed(() => duration.value ? Math.min(1, time.value / duration.value) : 0)
</script>

<template>
	<section class="bar" aria-label="Trình phát" :style="{ '--dir': direction }">
		<span class="line" :style="{ transform: `scaleX(${done})` }" />
		<button type="button" class="song" aria-label="Mở màn hình đang phát" @click="$emit('open')">
			<Transition name="flip" mode="out-in">
				<span :key="current.id">
					<CoverArt :cover="current.cover" :name="current.title" :color="current.color" eager />
					<span class="names"><b>{{ current.title }}</b><small>{{ current.artist }}</small></span>
				</span>
			</Transition>
		</button>
		<div class="center"><TransportKeys /><SeekBar id="seek" /></div>
		<label class="vol"><AppIcon name="volume" /><input id="volume" v-model.number="volume" type="range" min="0" max="1" step="0.05" :style="{ '--p': volume * 100 + '%' }" aria-label="Âm lượng"></label>
		<div class="mini">
			<button type="button" class="round" :aria-label="playing ? 'Tạm dừng' : 'Phát'" @click="toggle"><AppIcon :name="playing ? 'pause' : 'play'" /></button>
			<button type="button" class="icon" aria-label="Bài sau" @click="next"><AppIcon name="next" /></button>
		</div>
	</section>
</template>

<style scoped>
.bar { position: relative; display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 1.5fr) minmax(0, 1fr); align-items: center; gap: 20px; padding: 8px 14px; overflow: hidden; }
.song { padding: 0; border: 0; background: none; color: inherit; font: inherit; text-align: start; cursor: pointer; border-radius: 8px; }
.song > span { display: grid; grid-template-columns: 56px minmax(0, 1fr); align-items: center; gap: 12px; --round: 7px; }
.names { display: grid; }
b { font-weight: 600; }
small { font-size: 14px; color: var(--soft); }
b, small { overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
.vol { justify-self: end; display: flex; align-items: center; gap: 8px; color: var(--soft); }
.vol input { width: 110px; }
.mini, .line { display: none; }
.flip-enter-active, .flip-leave-active { transition: transform .22s ease-out, opacity .22s; }
.flip-enter-from { opacity: 0; transform: translateX(calc(var(--dir) * 26px)); }
.flip-leave-to { opacity: 0; transform: translateX(calc(var(--dir) * -26px)); }
@media (max-width: 760px) {
	.bar { grid-template-columns: minmax(0, 1fr) auto; gap: 8px; }
	.center, .vol { display: none; }
	.mini { display: flex; align-items: center; }
	.song > span { grid-template-columns: 48px minmax(0, 1fr); }
	.line { display: block; position: absolute; inset: 0 0 auto; height: 3px; background: var(--tint); transform-origin: left; }
}
</style>
