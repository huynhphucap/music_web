<script setup>
import { computed } from 'vue'
import AppIcon from './AppIcon.vue'
import { clock } from '../format.js'
import { usePlayer } from '../composables/usePlayer.js'

const { current, playing, time, duration, volume, shuffle, repeat, toggle, next, prev, seek, cycleRepeat } = usePlayer()
const percent = computed(() => duration.value ? time.value / duration.value * 100 : 0)
const repeatText = computed(() => ({ all: 'Lặp cả danh sách', one: 'Lặp một bài', off: 'Không lặp' })[repeat.value])
</script>

<template>
	<section class="bar" aria-label="Trình phát">
		<div class="seek">
			<span>{{ clock(time) }}</span>
			<input id="seek" type="range" min="0" :max="duration || 1" step="1" :value="time" :style="{ '--p': percent + '%' }" aria-label="Vị trí trong bài" :aria-valuetext="`${clock(time)} trên ${clock(duration)}`" @input="seek(+$event.target.value)">
			<span>{{ clock(duration) }}</span>
		</div>
		<p><b>{{ current.title }}</b><span>{{ current.artist }}</span></p>
		<div class="keys">
			<button type="button" class="icon" :class="{ off: !shuffle }" :aria-pressed="shuffle" aria-label="Phát ngẫu nhiên" title="Phát ngẫu nhiên" @click="shuffle = !shuffle"><AppIcon name="shuffle" /></button>
			<button type="button" class="icon" aria-label="Bài trước" @click="prev"><AppIcon name="prev" /></button>
			<button type="button" class="icon play" :aria-label="playing ? 'Tạm dừng' : 'Phát'" @click="toggle"><AppIcon :name="playing ? 'pause' : 'play'" /></button>
			<button type="button" class="icon" aria-label="Bài sau" @click="next()"><AppIcon name="next" /></button>
			<button type="button" class="icon rep" :class="{ off: repeat === 'off' }" :aria-label="repeatText" :title="repeatText" @click="cycleRepeat"><AppIcon name="repeat" /><i v-if="repeat === 'one'">1</i></button>
		</div>
		<label class="vol"><AppIcon name="volume" /><input id="volume" v-model.number="volume" type="range" min="0" max="1" step="0.05" :style="{ '--p': volume * 100 + '%' }" aria-label="Âm lượng"></label>
	</section>
</template>

<style scoped>
.bar { position: sticky; bottom: 0; z-index: 2; display: grid; grid-template-columns: minmax(0, 1fr) auto minmax(0, 1fr); align-items: center; gap: 0 20px; padding: 6px max(5vw, 16px) max(10px, env(safe-area-inset-bottom, 0px)); background: #cf2440; color: #fff; --track: #ffffff59; --fill: #fff; }
.seek { grid-column: 1 / -1; display: flex; align-items: center; gap: 12px; font-size: 14px; font-variant-numeric: tabular-nums; }
.seek input { flex: 1; }
p { margin: 0; display: grid; }
b, p span { overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
b { font: 600 19px/1.3 Phudu, 'Be Vietnam Pro', sans-serif; }
p span { font-size: 14px; }
.keys { display: flex; align-items: center; gap: 4px; }
.play { width: 54px; height: 54px; background: #fff; color: #c21e35; }
.off { opacity: .55; }
.rep { position: relative; }
i { position: absolute; right: 3px; top: 3px; font: 600 13px/17px 'Be Vietnam Pro', sans-serif; width: 17px; border-radius: 50%; background: #fff; color: #c21e35; }
.vol { justify-self: end; display: flex; align-items: center; gap: 8px; }
.vol input { width: 110px; }
@media (max-width: 620px) {
	.bar { grid-template-columns: minmax(0, 1fr); }
	.keys { justify-content: space-between; }
	.vol { display: none; }
	p { grid-template-columns: auto minmax(0, 1fr); align-items: baseline; gap: 10px; }
}
</style>
