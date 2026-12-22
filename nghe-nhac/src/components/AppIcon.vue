<script setup>
defineProps({ name: String })
const paths = {
	play: 'M7 4.5v15l12.5-7.5z',
	pause: 'M6 4.5h4.2v15H6zM13.8 4.5H18v15h-4.200z',
	next: 'M5 5v14l10-7zM16.500 5H19v14h-2.500z',
	prev: 'M19 5v14L9 12zM5 5h2.500v14H5z',
	heart: 'M12 20.500 4.300 12.900a4.900 4.900 0 0 1 6.900-7l.8.8.8-.8a4.900 4.900 0 0 1 6.900 7z',
}
const lines = {
	shuffle: 'M3 7h3.500c5 0 6 10 11 10H21M3 17h3.500c1.900 0 3.200-1.500 4.300-3.300M13.200 9.800C14.300 8.200 15.600 7 17.500 7H21M18.500 4.500 21 7l-2.500 2.500M18.500 14.500 21 17l-2.500 2.500',
	repeat: 'M4 11V9.500A2.500 2.500 0 0 1 6.500 7H20M17.500 4.500 20 7l-2.500 2.500M20 13v1.500a2.500 2.500 0 0 1-2.500 2.500H4M6.500 14.500 4 17l2.500 2.500',
	volume: 'M4 9.500v5h3.500L12 18.500v-13L7.500 9.500zM15.500 9a4.200 4.200 0 0 1 0 6M18 6.500a7.800 7.800 0 0 1 0 11',
	plus: 'M12 5v14M5 12h14',
	edit: 'M4 20l1-4.500L16 4.500l3.500 3.500L8.500 19z',
	trash: 'M4.500 7h15M9.500 7V4.500h5V7M6.500 7l1 12.500h9l1-12.500',
}
</script>

<template>
	<svg viewBox="0 0 24 24" width="24" height="24" aria-hidden="true">
		<path v-if="paths[name]" :d="paths[name]" fill="currentColor" />
		<path v-else :d="lines[name]" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" />
	</svg>
</template>
