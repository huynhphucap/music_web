<script setup>
import AppIcon from './AppIcon.vue'
import CoverArt from './CoverArt.vue'
import MoodScene from './MoodScene.vue'
import SeekBar from './SeekBar.vue'
import SoundWave from './SoundWave.vue'
import TransportKeys from './TransportKeys.vue'
import { sceneOf } from '../songs.js'
import { useLibrary } from '../composables/useLibrary.js'
import { usePlayer } from '../composables/usePlayer.js'

defineProps({ sheet: Boolean })
defineEmits(['close', 'menu'])
const { notes, liked, toggleLike } = useLibrary()
const { video, current, playing, direction, upcoming, play } = usePlayer()
</script>

<template>
	<div class="now" :style="{ '--dir': direction }">
		<Transition name="wash"><div :key="current.id" class="wash tone" :style="{ '--c': current.color }"><MoodScene :kind="sceneOf(current.id)" /></div></Transition>
		<header>
			<button v-if="sheet" type="button" class="icon" aria-label="Thu nhỏ" @click="$emit('close')"><AppIcon name="down" /></button>
			<h2>Đang phát</h2>
			<button type="button" class="icon" :aria-label="`Tuỳ chọn cho ${current.title}`" @click="$emit('menu', current)"><AppIcon name="more" /></button>
		</header>
		<div v-if="!video" class="stage">
			<Transition name="swap">
				<div :key="current.id" class="sleeve" :class="{ out: playing }">
					<div class="disc"><svg viewBox="0 0 200 200" :class="{ spin: playing }" aria-hidden="true"><circle cx="100" cy="100" r="100" fill="#0d0a10" /><g fill="none" stroke="#3a3340"><circle cx="100" cy="100" r="88" /><circle cx="100" cy="100" r="76" /><circle cx="100" cy="100" r="64" /><circle cx="100" cy="100" r="52" /></g><path d="M100 100 66 6a100 100 0 0 1 34-6zM100 100l34 94a100 100 0 0 1-34 6z" fill="#fff" opacity=".1" /><circle cx="100" cy="100" r="36" :fill="current.color" /><circle cx="100" cy="100" r="5" fill="#f6f1f3" /></svg></div>
					<CoverArt :cover="current.cover" :name="current.title" :color="current.color" eager />
				</div>
			</Transition>
		</div>
		<div class="title">
			<div>
				<Transition name="rise" mode="out-in"><p :key="current.id" aria-live="polite"><b>{{ current.title }}</b><span>{{ current.artist }}</span></p></Transition>
			</div>
			<button type="button" class="icon heart" :class="{ on: liked.has(current.id) }" :aria-pressed="liked.has(current.id)" :aria-label="`Yêu thích ${current.title}`" @click="toggleLike(current.id)"><AppIcon name="heart" /></button>
		</div>
		<p v-if="notes[current.id]" class="note">{{ notes[current.id] }}</p>
		<SoundWave />
		<template v-if="sheet"><SeekBar id="seek-sheet" /><TransportKeys class="big" /></template>
		<section v-if="upcoming.length">
			<h3>Tiếp theo</h3>
			<TransitionGroup tag="ul" name="queue">
				<li v-for="s in upcoming" :key="s.id"><button type="button" @click="play(s)"><CoverArt :cover="s.cover" :name="s.title" :color="s.color" /><span><b>{{ s.title }}</b><small>{{ s.artist }}</small></span></button></li>
			</TransitionGroup>
		</section>
	</div>
</template>

<style scoped>
.now { position: relative; isolation: isolate; min-height: 100%; padding: 12px 18px 20px; overflow: hidden; }
.wash { position: absolute; inset: 0; z-index: -1; background: linear-gradient(var(--deep), transparent 460px); }
.wash :deep(.scene) { height: 460px; mask-image: linear-gradient(#000 40%, transparent); }
.note { margin-top: 6px; padding-left: 12px; border-left: 3px solid var(--tint); font-size: 15px; overflow-wrap: anywhere; }
.wash-enter-active, .wash-leave-active { transition: opacity .9s; }
.wash-enter-from, .wash-leave-to { opacity: 0; }
header { display: flex; align-items: center; justify-content: space-between; min-height: 44px; }
h2 { margin: 0; font-size: 16px; font-weight: 600; }
.stage { position: relative; width: 84%; max-width: 380px; aspect-ratio: 1; margin: 10px auto 22px 0; }
.sleeve { position: absolute; inset: 0; --round: 10px; }
.sleeve :deep(.cover) { position: relative; box-shadow: 0 14px 34px #0007; }
.disc { position: absolute; inset: 4%; transition: transform .8s cubic-bezier(.2, .7, .2, 1); }
.out .disc { transform: translateX(22%); }
.disc svg { display: block; width: 100%; }
.spin { animation: spin 4s linear infinite; }
@keyframes spin { to { transform: rotate(360deg); } }
.swap-enter-active, .swap-leave-active { transition: transform .55s cubic-bezier(.2, .7, .2, 1), opacity .4s; }
.swap-enter-from { opacity: 0; transform: translateX(calc(var(--dir) * 70%)) rotate(calc(var(--dir) * 10deg)) scale(.86); }
.swap-leave-to { opacity: 0; transform: translateX(calc(var(--dir) * -70%)) rotate(calc(var(--dir) * -10deg)) scale(.86); }
.title { display: flex; align-items: center; gap: 8px; }
.title > div { flex: 1; min-height: 60px; overflow: hidden; }
p { margin: 0; }
p b { display: block; font: italic 700 25px/1.25 'Playfair Display', Georgia, serif; }
p span { color: var(--soft); }
.rise-enter-active, .rise-leave-active { transition: transform .28s ease-out, opacity .28s; }
.rise-enter-from { opacity: 0; transform: translateY(24px); }
.rise-leave-to { opacity: 0; transform: translateY(-24px); }
.big { margin: 8px 0; transform-origin: center; gap: 12px; }
.big :deep(.round) { width: 64px; height: 64px; }
h3 { margin: 22px 0 6px; font-size: 14px; font-weight: 500; color: var(--soft); }
ul { position: relative; list-style: none; margin: 0 -8px; padding: 0; }
li { width: 100%; }
li button { display: grid; grid-template-columns: 42px minmax(0, 1fr); align-items: center; gap: 12px; width: 100%; padding: 6px 8px; border: 0; border-radius: 8px; background: none; color: inherit; font: inherit; text-align: start; cursor: pointer; --round: 5px; }
li button:hover { background: #ffffff14; }
li span:last-child { display: grid; line-height: 1.4; }
li b { font-weight: 500; font-size: 15px; }
small { font-size: 13px; color: var(--soft); }
li b, small { overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
.queue-move, .queue-enter-active, .queue-leave-active { transition: transform .4s, opacity .3s; }
.queue-enter-from, .queue-leave-to { opacity: 0; }
.queue-leave-active { position: absolute; }
@media (max-width: 1179px) { .stage { margin-left: 0; } .now { max-width: 480px; margin: 0 auto; overflow: visible; } .wash { inset: 0 -100vw; } }
</style>
