<script setup>
import { computed, onBeforeUnmount, onMounted, ref } from 'vue'
import AppIcon from './components/AppIcon.vue'
import PlayerBar from './components/PlayerBar.vue'
import SongRow from './components/SongRow.vue'
import TurntableDeck from './components/TurntableDeck.vue'
import { useLibrary } from './composables/useLibrary.js'
import { usePlayer } from './composables/usePlayer.js'
import { plain } from './format.js'

const { all, liked, notice, load, add, edit, remove, toggleLike } = useLibrary()
const { current, playing, time, duration, play, toggle, seek, forget } = usePlayer()

const tab = ref('all')
const query = ref('')
const dragging = ref(false)
const picker = ref(null)

const tabs = computed(() => [
	{ id: 'all', name: 'Tất cả', list: all.value },
	{ id: 'liked', name: 'Yêu thích', list: all.value.filter(s => liked.has(s.id)) },
	{ id: 'own', name: 'Tôi thêm', list: all.value.filter(s => s.own) },
])
const shown = computed(() => {
	const q = plain(query.value.trim())
	return tabs.value.find(t => t.id === tab.value).list.filter(s => plain(`${s.title} ${s.artist}`).includes(q))
})
const empty = computed(() => {
	if (query.value.trim()) return `Không có bài nào khớp “${query.value.trim()}”.`
	return tab.value === 'liked' ? 'Bấm trái tim ở một bài để cất bài đó vào đây.' : 'Chưa có bài nào. Bấm “Thêm nhạc” hoặc kéo file vào trang.'
})
const progress = computed(() => duration.value ? Math.min(1, time.value / duration.value) : 0)

const press = song => song.id === current.value.id ? toggle() : play(song, shown.value)

function drop(song) {
	forget(song.id)
	remove(song)
}

function pick(e) {
	add([...e.target.files])
	e.target.value = ''
}

function onDrop(e) {
	dragging.value = false
	if (e.dataTransfer.files.length) add([...e.dataTransfer.files])
}

function onKey(e) {
	if (e.ctrlKey || e.metaKey || e.altKey || e.target.closest('input, button, a')) return
	if (e.key === ' ') { e.preventDefault(); toggle() }
	if (e.key === 'ArrowRight') seek(Math.min(duration.value, time.value + 5))
	if (e.key === 'ArrowLeft') seek(Math.max(0, time.value - 5))
}

const exportRows = e => e.detail.setRows('#list', all.value.map(s => ({
	'Bài hát': s.title, 'Nghệ sĩ': s.artist, 'Nguồn': s.license, 'Yêu thích': liked.has(s.id) ? 'Có' : '',
})))

onMounted(() => {
	load()
	addEventListener('keydown', onKey)
	addEventListener('claude:export', exportRows)
})
onBeforeUnmount(() => {
	removeEventListener('keydown', onKey)
	removeEventListener('claude:export', exportRows)
})
</script>

<template>
	<div class="page" @dragover.prevent="dragging = true" @dragleave.self="dragging = false" @drop.prevent="onDrop">
		<header class="band hero">
			<div class="words">
				<h1>Góc nhạc của&nbsp;tôi</h1>
				<p>Những bài tôi thích, gom về một chỗ. Đặt kim xuống là nghe.</p>
				<div class="cta">
					<button type="button" class="solid big" @click="toggle"><AppIcon :name="playing ? 'pause' : 'play'" />{{ playing ? 'Tạm dừng' : 'Nghe ngay' }}</button>
					<button type="button" class="ghost big" @click="picker.click()"><AppIcon name="plus" />Thêm nhạc</button>
				</div>
				<input id="files" ref="picker" type="file" accept="audio/*" multiple hidden @change="pick">
			</div>
			<TurntableDeck :song="current" :playing="playing" :progress="progress" @toggle="toggle" />
		</header>

		<main class="band list" :class="{ dragging }">
			<div class="tools">
				<div class="tabs" role="group" aria-label="Lọc bài hát">
					<button v-for="t in tabs" :key="t.id" type="button" :aria-pressed="tab === t.id" @click="tab = t.id">{{ t.name }} <small>{{ t.list.length }}</small></button>
				</div>
				<input id="search" v-model="query" type="search" placeholder="Tìm tên bài, nghệ sĩ" aria-label="Tìm bài hát">
			</div>
			<ul id="list">
				<SongRow v-for="s in shown" :key="s.id" :song="s" :active="s.id === current.id" :playing="playing" :liked="liked.has(s.id)"
					@play="press(s)" @like="toggleLike(s.id)" @remove="drop(s)" @edit="(t, a) => edit(s, t, a)" />
			</ul>
			<p v-if="!shown.length" class="empty">{{ empty }}</p>
		</main>

		<footer class="band">
			<h2>Nhạc ở đây từ đâu ra</h2>
			<div class="cols">
				<p><b>Sáng tác riêng.</b> Năm bài được viết và tổng hợp âm thanh bằng mã cho trang này, phát hành theo CC0: ai cũng được nghe, chép, dùng lại.</p>
				<p><b>Giai điệu công cộng.</b> Bach, Beethoven và Gruber mất đã hơn 150 năm, tác phẩm hết hạn bảo hộ. Bản thu cũng được tạo mới, không lấy của ai.</p>
				<p><b>File bạn thêm.</b> Chỉ nằm trong trình duyệt trên máy bạn, không tải lên mạng. Xoá dữ liệu trình duyệt thì bài cũng mất, nên hãy giữ file gốc.</p>
			</div>
		</footer>

		<div class="toast" role="status" aria-live="polite">
			<p v-if="notice">{{ notice.text }} <button v-if="notice.undo" type="button" @click="notice.undo()">Hoàn tác</button></p>
		</div>
		<PlayerBar />
	</div>
</template>

<style scoped>
.hero { padding-block: clamp(20px, 2.5vw, 32px); display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 1fr); gap: clamp(20px, 4vw, 64px); align-items: center; background: var(--sun); color: var(--on-sun); }
h1 { margin: 0; font: 800 clamp(38px, 5vw, 52px)/1.12 Phudu, 'Be Vietnam Pro', sans-serif; text-wrap: balance; }
.words p { font-size: 17px; max-width: 34ch; margin: 14px 0 24px; }
.cta { display: flex; flex-wrap: wrap; gap: 10px; }
.list { flex: 1; background: var(--bg); }
.dragging { outline: 4px dashed var(--hot); outline-offset: -12px; }
.tools { display: flex; flex-wrap: wrap; justify-content: space-between; gap: 14px; margin-bottom: 12px; }
.tabs { display: flex; flex-wrap: wrap; gap: 6px; }
.tabs button { min-height: 44px; padding: 0 16px; border: 0; border-radius: 22px; background: none; color: inherit; font: 500 16px 'Be Vietnam Pro', sans-serif; cursor: pointer; }
.tabs button[aria-pressed=true] { background: var(--ink); color: var(--bg); }
small { font-size: 14px; opacity: .75; }
#search { flex: 0 1 280px; }
ul { list-style: none; margin: 0; padding: 0; }
.empty { padding: 40px 0; margin: 0; font-size: 17px; }
footer { background: var(--plum); color: #fbeedd; }
h2 { margin: 0 0 18px; font: 800 32px/1.15 Phudu, 'Be Vietnam Pro', sans-serif; }
.cols { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 32px; }
.cols p { margin: 0; }
.cols b { display: block; font: 600 20px/1.5 Phudu, 'Be Vietnam Pro', sans-serif; color: #f6b21b; }
.toast { position: sticky; bottom: 124px; z-index: 3; height: 0; display: flex; justify-content: center; align-items: end; padding: 0 16px; }
.toast p { margin: 0; padding: 12px 18px; border-radius: 12px; background: #fff; color: #2a1230; box-shadow: 0 6px 24px #0005; }
.toast button { min-height: 32px; border: 0; background: none; color: #c21e35; font: 600 16px 'Be Vietnam Pro', sans-serif; cursor: pointer; }
@media (max-width: 860px) { .cols { grid-template-columns: minmax(0, 1fr); gap: 18px; } }
@media (max-width: 620px) {
	.hero { grid-template-columns: minmax(0, 1fr); }
	#search { flex: 1 1 100%; }
	.tabs button { padding: 0 13px; }
}
</style>
