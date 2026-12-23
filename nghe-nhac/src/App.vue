<script setup>
import { computed, nextTick, onBeforeUnmount, onMounted, ref, watch } from 'vue'
import AppIcon from './components/AppIcon.vue'
import HomeView from './components/HomeView.vue'
import ListView from './components/ListView.vue'
import NowPlaying from './components/NowPlaying.vue'
import PlayerBar from './components/PlayerBar.vue'
import SideLibrary from './components/SideLibrary.vue'
import SongMenu from './components/SongMenu.vue'
import VideoDock from './components/VideoDock.vue'
import { useLibrary } from './composables/useLibrary.js'
import { usePlayer } from './composables/usePlayer.js'
import { plain } from './format.js'

const { all, notice, load, add, collection, createPlaylist } = useLibrary()
const { dismissVideo, video, current, time, duration, toggle, seek } = usePlayer()

const EMPTY = {
	liked: 'Chưa có bài nào. Bấm trái tim ở một bài để cất vào đây.',
	own: 'Chưa có bài nào. Bấm “Thêm nhạc” hoặc kéo file vào trang.',
}
const readHash = () => location.hash.slice(1) || 'home'
const view = ref(readHash())
const query = ref('')
const dragging = ref(false)
const sheet = ref(false)
const picker = ref(null)
const menu = ref(null)
const scroller = ref(null)

const list = computed(() => {
	const q = plain(query.value.trim())
	if (q) return { id: 'search', name: 'Kết quả tìm kiếm', note: `Cho “${query.value.trim()}”`, songs: all.value.filter(s => plain(`${s.title} ${s.artist}`).includes(q)) }
	return collection(view.value)
})
const screen = computed(() => list.value ? list.value.id : view.value === 'library' ? 'library' : 'home')
const empty = computed(() => query.value.trim() ? 'Không có bài nào khớp. Thử gõ ít chữ hơn.' : EMPTY[view.value] ?? 'Danh sách còn trống. Bấm dấu ba chấm ở một bài để thêm vào đây.')

watch(screen, async () => { await nextTick(); scroller.value.scrollTop = 0 })

function onHash() {
	view.value = readHash()
	query.value = ''
	sheet.value = false
}

function closeVideo() {
	sheet.value = false
	dismissVideo()
}

const create = () => { location.hash = createPlaylist() }

function pickFiles(e) {
	const files = [...e.target.files]
	e.target.value = ''
	addFiles(files)
}

async function addFiles(files) {
	if (!files.length) return
	await add(files)
	location.hash = 'own'
}

function onDrop(e) {
	dragging.value = false
	addFiles([...e.dataTransfer.files])
}

function onKey(e) {
	if (e.key === 'Escape') sheet.value = false
	if (e.ctrlKey || e.metaKey || e.altKey || e.target.closest?.('input, button, a, dialog')) return
	if (e.key === ' ') { e.preventDefault(); toggle() }
	if (e.key === 'ArrowRight') seek(Math.min(duration.value, time.value + 5))
	if (e.key === 'ArrowLeft') seek(Math.max(0, time.value - 5))
}

onMounted(() => {
	load()
	addEventListener('keydown', onKey)
	addEventListener('hashchange', onHash)
})
onBeforeUnmount(() => {
	removeEventListener('keydown', onKey)
	removeEventListener('hashchange', onHash)
})
</script>

<template>
	<div class="shell tone" :class="{ dragging, 'has-video': video, cinema: video && sheet }" :style="{ '--c': current.color }" @dragover.prevent="dragging = true" @dragleave.self="dragging = false" @drop.prevent="onDrop">
		<header class="top">
			<a class="brand" href="#home" aria-label="Góc nhạc của tôi, về trang chủ">
				<svg viewBox="0 0 40 40" aria-hidden="true"><circle cx="20" cy="20" r="20" /><path d="M11 26V15M17 29V11M23 25v-9M29 28V13" /></svg>
				<span>Góc nhạc</span>
			</a>
			<label class="find"><AppIcon name="search" /><input id="search" v-model="query" type="search" placeholder="Tìm tên bài, nghệ sĩ" aria-label="Tìm bài hát"></label>
			<button type="button" class="chip" aria-label="Thêm nhạc" @click="picker.click()"><AppIcon name="plus" /><span>Thêm nhạc</span></button>
			<input id="files" ref="picker" type="file" accept="audio/*" multiple hidden @change="pickFiles">
		</header>

		<aside class="panel side"><SideLibrary :view="view" @create="create" /></aside>

		<main ref="scroller" class="panel">
			<Transition name="page" mode="out-in">
				<ListView v-if="list" :key="list.id" :list="list" :empty="empty" @add="picker.click()" @menu="menu.open($event)" />
				<SideLibrary v-else-if="screen === 'library'" :view="view" @create="create" />
				<HomeView v-else @menu="menu.open($event)" />
			</Transition>
		</main>

		<VideoDock class="video" :big="sheet" @size="sheet = !sheet" @close="closeVideo" />

		<aside class="panel right" aria-label="Đang phát"><NowPlaying @menu="menu.open($event)" /></aside>

		<div class="panel foot">
			<PlayerBar @open="sheet = true" />
			<nav class="tabs" aria-label="Điều hướng">
				<a href="#home" :aria-current="screen === 'home' ? 'page' : undefined"><AppIcon name="home" />Trang chủ</a>
				<a href="#library" :aria-current="screen === 'library' ? 'page' : undefined"><AppIcon name="library" />Thư viện</a>
				<a href="#liked" :aria-current="screen === 'liked' ? 'page' : undefined"><AppIcon name="heart" />Yêu thích</a>
			</nav>
		</div>

		<Transition name="sheet"><div v-if="sheet && !video" class="sheet" role="dialog" aria-label="Đang phát"><NowPlaying sheet @close="sheet = false" @menu="menu.open($event)" /></div></Transition>
		<SongMenu ref="menu" />
		<div class="toast" role="status" aria-live="polite">
			<Transition name="page"><p v-if="notice">{{ notice.text }} <button v-if="notice.undo" type="button" @click="notice.undo()">Hoàn tác</button></p></Transition>
		</div>
	</div>
</template>

<style scoped>
.shell { height: 100%; display: grid; grid-template: "top top top" auto "side main right" minmax(0, 1fr) "foot foot foot" auto / 270px minmax(0, 1fr) 310px; gap: 8px; padding: 8px; }
.dragging { outline: 3px dashed var(--tint); outline-offset: -6px; }
.panel { border-radius: 14px; background: var(--panel); overflow: hidden auto; scrollbar-width: thin; scrollbar-color: #ffffff30 transparent; }
.top { grid-area: top; display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 480px) minmax(0, 1fr); align-items: center; gap: 14px; padding: 2px 8px; }
.top .chip { justify-self: end; }
.brand { display: flex; align-items: center; gap: 10px; color: inherit; text-decoration: none; font: italic 700 23px/1.2 'Playfair Display', Georgia, serif; }
.brand svg { flex: none; width: 38px; }
.brand circle { fill: var(--tint); transition: fill .6s; }
.brand path { stroke: var(--night); stroke-width: 3; stroke-linecap: round; }
.find { position: relative; color: var(--soft); }
.find svg { position: absolute; left: 14px; top: 11px; }
.find input { width: 100%; padding-left: 46px; border-color: transparent; background: var(--raise); }
.side { grid-area: side; }
main { grid-area: main; position: relative; container-type: inline-size; --gut: clamp(16px, 2.2vw, 30px); }
.right { grid-area: right; }
.video { grid-area: video; }
.video.big { grid-area: 1 / 1 / -2 / -1; z-index: 5; }
.has-video { grid-template: "top top top" auto "side main video" auto "side main right" minmax(0, 1fr) "foot foot foot" auto / 270px minmax(0, 1fr) 310px; }
.foot { grid-area: foot; overflow: hidden; }
.tabs { display: none; }
.sheet { position: fixed; inset: 0; z-index: 5; overflow: hidden auto; background: var(--night); padding-bottom: env(safe-area-inset-bottom, 0px); }
.sheet-enter-active, .sheet-leave-active { transition: transform .38s cubic-bezier(.2, .7, .2, 1); }
.sheet-enter-from, .sheet-leave-to { transform: translateY(100%); }
.page-enter-active, .page-leave-active { transition: opacity .16s, transform .16s; }
.page-enter-from { opacity: 0; transform: translateY(8px); }
.page-leave-to { opacity: 0; }
.toast { position: fixed; z-index: 6; left: 16px; right: 16px; bottom: 112px; display: grid; justify-items: center; pointer-events: none; }
.toast p { margin: 0; padding: 12px 18px; border-radius: 12px; background: #f6f1f3; color: var(--night); box-shadow: 0 8px 30px #0008; pointer-events: auto; }
.toast button { min-height: 32px; border: 0; background: none; color: #a3182f; font: 600 16px 'Be Vietnam Pro', sans-serif; cursor: pointer; }
.cinema .toast { top: auto; bottom: 14px; }
@media (max-width: 1179px) {
	.shell { grid-template: "top top" auto "side main" minmax(0, 1fr) "foot foot" auto / 230px minmax(0, 1fr); }
	.has-video { grid-template: "top top" auto "side main" minmax(0, 1fr) "video main" auto "foot foot" auto / 230px minmax(0, 1fr); }
	.right { display: none; }
}
@media (max-width: 860px) {
	.shell { grid-template: "top" auto "main" minmax(0, 1fr) "foot" auto / minmax(0, 1fr); gap: 6px; padding: 6px 0 0; }
	.has-video { grid-template: "top" auto "main" minmax(0, 1fr) "video" auto "foot" auto / minmax(0, 1fr); }
	.side { display: none; }
	.top { grid-template-columns: auto minmax(0, 1fr) auto; gap: 8px; padding: 2px 12px; }
	.panel { border-radius: 0; }
	.foot { padding-bottom: env(safe-area-inset-bottom, 0px); }
	.tabs { display: grid; grid-template-columns: repeat(3, 1fr); }
	.tabs a { display: grid; justify-items: center; padding: 6px 0 8px; color: var(--soft); font-size: 13px; text-decoration: none; }
	.tabs a[aria-current] { color: var(--tint); }
	.toast { bottom: 150px; }
	.has-video:not(.cinema) .toast { top: 70px; bottom: auto; }
}
@media (max-width: 560px) { .brand span, .top .chip span { display: none; } .top .chip { width: 44px; padding: 0; justify-content: center; } }
</style>
