<script setup>
import { computed } from 'vue'
import AppIcon from './AppIcon.vue'
import { usePlayer } from '../composables/usePlayer.js'

const { playing, waiting, shuffle, repeat, toggle, next, prev, toggleShuffle, cycleRepeat } = usePlayer()
const repeatText = computed(() => ({ all: 'Lặp cả danh sách', one: 'Lặp một bài', off: 'Không lặp' })[repeat.value])
</script>

<template>
	<div class="keys">
		<button type="button" class="icon" :class="{ lit: shuffle }" :aria-pressed="shuffle" aria-label="Phát ngẫu nhiên" title="Phát ngẫu nhiên" @click="toggleShuffle"><AppIcon name="shuffle" /></button>
		<button type="button" class="icon strong" aria-label="Bài trước" @click="prev"><AppIcon name="prev" /></button>
		<button type="button" class="round" :class="{ waiting: waiting && playing }" :aria-label="playing ? 'Tạm dừng' : 'Phát'" @click="toggle"><AppIcon :name="playing ? 'pause' : 'play'" /></button>
		<button type="button" class="icon strong" aria-label="Bài sau" @click="next"><AppIcon name="next" /></button>
		<button type="button" class="icon rep" :class="{ lit: repeat !== 'off' }" :aria-label="repeatText" :title="repeatText" @click="cycleRepeat"><AppIcon name="repeat" /><i v-if="repeat === 'one'">1</i></button>
	</div>
</template>

<style scoped>
.keys { display: flex; align-items: center; justify-content: center; gap: 6px; }
.strong { color: var(--ink); }
.lit { color: var(--tint); }
.rep { position: relative; }
i { position: absolute; right: 4px; top: 3px; width: 16px; border-radius: 50%; background: var(--tint); color: var(--night); font: 600 13px/16px 'Be Vietnam Pro', sans-serif; }
.waiting { animation: wait 1s ease-in-out infinite alternate; }
@keyframes wait { to { opacity: .55; } }
</style>
