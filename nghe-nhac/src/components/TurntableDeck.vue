<script setup>
import { computed } from 'vue'

const props = defineProps({ song: Object, playing: Boolean, progress: Number })
defineEmits(['toggle'])

// Cần máy hát đi từ mép đĩa vào gần nhãn theo tiến độ bài
const arm = computed(() => props.playing || props.progress > 0 ? 17 + props.progress * 20 : 0)
const grooves = [226, 212, 198, 184, 170, 156, 142, 128, 114]
</script>

<template>
	<button class="deck" type="button" :aria-label="playing ? 'Tạm dừng' : `Phát ${song.title}`" @click="$emit('toggle')">
		<svg viewBox="0 0 720 560" role="presentation">
			<rect x="26" y="40" width="680" height="510" rx="30" class="cast" />
			<rect x="10" y="10" width="690" height="520" rx="30" class="side" />
			<rect x="10" y="10" width="690" height="500" rx="30" class="top" />
			<path d="M40 11.500h630" class="edge" />
			<circle cx="282" cy="272" r="244" class="castdisc" />
			<circle cx="274" cy="260" r="246" fill="#c9bfc4" />
			<circle cx="274" cy="260" r="240" fill="#1b0d20" />
			<g class="disc" :class="{ spin: playing }">
				<circle v-for="r in grooves" :key="r" cx="274" cy="260" :r="r" fill="none" stroke="#3a2542" stroke-width="2" />
				<path d="M274 260 L190 38 A238 238 0 0 1 274 22Z M274 260 L358 482 A238 238 0 0 1 274 498Z" fill="#fff" opacity=".07" />
				<circle cx="274" cy="260" r="88" :fill="song.color" class="label" />
				<path d="M186 260a88 88 0 0 0 176 0z" fill="#000" opacity=".16" />
				<circle cx="274" cy="260" r="66" fill="none" stroke="#fff" stroke-width="2" opacity=".55" />
				<path d="M262 226v42a13 11 0 1 1-6-9v-44l40-9v52a13 11 0 1 1-6-9v-29z" fill="#fff" />
			</g>
			<circle cx="274" cy="260" r="6" fill="#efe7ea" />
			<g :style="{ transform: `rotate(${arm}deg)` }" class="arm">
				<path d="M618 118 L618 330 L584 420" class="armcast" />
				<path d="M610 60 L610 320 L574 412" class="tube" />
				<path d="M563 404l24 9-13 38-24-9z" fill="#e8354a" />
				<rect x="592" y="42" width="36" height="42" rx="7" fill="#2a1230" />
			</g>
			<circle cx="610" cy="110" r="38" fill="#8e7f8a" />
			<circle cx="608" cy="107" r="34" fill="#efe7ea" />
			<circle cx="608" cy="107" r="13" fill="#8e7f8a" />
			<g>
				<circle cx="622" cy="456" r="29" fill="#7f1626" />
				<circle cx="620" cy="452" r="28" fill="#e8354a" />
				<path v-if="playing" d="M610 440h7v24h-7zM623 440h7v24h-7z" fill="#fff" />
				<path v-else d="M612 438v28l23-14z" fill="#fff" />
			</g>
		</svg>
	</button>
</template>

<style scoped>
.deck { display: block; width: 100%; max-width: 500px; justify-self: end; padding: 0; border: 0; background: none; cursor: pointer; border-radius: 30px; }
svg { display: block; width: 100%; height: auto; overflow: visible; }
.cast { fill: var(--cast); }
.side { fill: var(--deck-side); }
.top { fill: var(--deck); }
.edge { stroke: #fff; stroke-width: 3; opacity: .5; }
.castdisc { fill: #000; opacity: .18; }
.disc, .label { transition: fill .4s; }
.disc { transform-origin: 274px 260px; }
.spin { animation: spin 3.6s linear infinite; }
.arm { transform-origin: 608px 107px; transition: transform .6s ease-out; }
.tube { fill: none; stroke: #efe7ea; stroke-width: 11; stroke-linejoin: round; stroke-linecap: round; }
.armcast { fill: none; stroke: #000; stroke-width: 11; opacity: .22; stroke-linejoin: round; }
@keyframes spin { to { transform: rotate(360deg); } }
@media (prefers-reduced-motion: reduce) { .spin { animation: none; } .arm { transition: none; } }
</style>
