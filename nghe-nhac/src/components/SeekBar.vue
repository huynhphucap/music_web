<script setup>
import { computed } from 'vue'
import { clock } from '../format.js'
import { usePlayer } from '../composables/usePlayer.js'

defineProps({ id: String })
const { time, duration, seek } = usePlayer()
const percent = computed(() => duration.value ? time.value / duration.value * 100 : 0)
</script>

<template>
	<div>
		<span>{{ clock(time) }}</span>
		<input :id="id" type="range" min="0" :max="Math.floor(duration) || 1" step="1" :value="time" :style="{ '--p': percent + '%' }" aria-label="Vị trí trong bài" :aria-valuetext="`${clock(time)} trên ${clock(duration)}`" @input="seek(+$event.target.value)">
		<span>{{ clock(duration) }}</span>
	</div>
</template>

<style scoped>
div { display: flex; align-items: center; gap: 10px; font-size: 13px; color: var(--soft); font-variant-numeric: tabular-nums; }
input { flex: 1; }
</style>
