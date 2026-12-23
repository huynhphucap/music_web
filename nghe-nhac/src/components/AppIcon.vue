<script setup>
defineProps({ name: String })
const paths = {
	more: 'M3.5 12a2 2 0 1 0 4 0 2 2 0 0 0-4 0zM10 12a2 2 0 1 0 4 0 2 2 0 0 0-4 0zM16.5 12a2 2 0 1 0 4 0 2 2 0 0 0-4 0z',
	play: 'M7 4.5v15l12.5-7.5z',
	pause: 'M6 4.5h4.2v15H6zM13.8 4.5H18v15h-4.2z',
	next: 'M5 5v14l10-7zM16.5 5H19v14h-2.5z',
	prev: 'M19 5v14L9 12zM5 5h2.5v14H5z',
	heart: 'M12 20.5 4.3 12.9a4.9 4.9 0 0 1 6.9-7l.8.8.8-.8a4.9 4.9 0 0 1 6.9 7z',
}
const lines = {
	home: 'M4 11 12 4.5l8 6.5v8.5h-5.5V14h-5v5.5H4z',
	search: 'M10.5 4.5a6 6 0 1 1 0 12 6 6 0 0 1 0-12zM15 15l5 5',
	library: 'M5 4.5v15M10 4.5v15M14.5 5l5 14',
	close: 'M6 6l12 12M18 6 6 18',
	grow: 'M14 4.5h5.5V10M19.5 4.5 13 11M10 19.5H4.5V14M4.5 19.5 11 13',
	down: 'M5 9l7 7 7-7',
	left: 'M15 5l-7 7 7 7',
	right: 'M9 5l7 7-7 7',
	check: 'M5 12.5l4.5 4.5L19 7.5',
	shuffle: 'M3 7h3.5c5 0 6 10 11 10H21M3 17h3.5c1.9 0 3.2-1.5 4.3-3.3M13.2 9.8C14.3 8.2 15.6 7 17.5 7H21M18.5 4.5 21 7l-2.5 2.5M18.5 14.5 21 17l-2.5 2.5',
	repeat: 'M4 11V9.5A2.5 2.5 0 0 1 6.5 7H20M17.5 4.5 20 7l-2.5 2.5M20 13v1.5a2.5 2.5 0 0 1-2.5 2.5H4M6.5 14.5 4 17l2.5 2.5',
	volume: 'M4 9.5v5h3.5L12 18.5v-13L7.5 9.5zM15.5 9a4.2 4.2 0 0 1 0 6M18 6.5a7.8 7.8 0 0 1 0 11',
	plus: 'M12 5v14M5 12h14',
	edit: 'M4 20l1-4.5L16 4.5l3.5 3.5L8.5 19z',
	trash: 'M4.5 7h15M9.5 7V4.5h5V7M6.5 7l1 12.5h9l1-12.5',
}
</script>

<template>
	<svg viewBox="0 0 24 24" width="24" height="24" aria-hidden="true">
		<path v-if="paths[name]" :d="paths[name]" fill="currentColor" />
		<path v-else :d="lines[name]" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" />
	</svg>
</template>
