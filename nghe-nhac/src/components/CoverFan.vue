<script setup>
import CoverArt from './CoverArt.vue'
defineProps({ songs: Array })
</script>

<template>
	<span class="fan" aria-hidden="true">
		<span v-for="s in songs.slice(0, 3)" :key="s.id"><CoverArt :cover="s.cover" :name="s.title" :color="s.color" eager /></span>
	</span>
</template>

<style scoped>
.fan { position: relative; display: block; width: 100%; aspect-ratio: 1.5; }
.fan > span { position: absolute; top: 7%; left: 50%; width: 55%; margin-left: -27.5%; border-radius: 10px; box-shadow: 0 10px 26px #0006; transition: transform .5s cubic-bezier(.2, .7, .2, 1); }
.fan > :nth-child(1) { z-index: 3; }
.fan > :nth-child(2) { z-index: 2; transform: translateX(-38%) rotate(-9deg) scale(.86); }
.fan > :nth-child(3) { z-index: 1; transform: translateX(38%) rotate(9deg) scale(.86); }
</style>
