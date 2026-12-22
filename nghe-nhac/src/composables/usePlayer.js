import { computed, ref, watch } from 'vue'
import { recall, remember } from '../db.js'
import { useLibrary } from './useLibrary.js'

const { all, files, say } = useLibrary()
const audio = new Audio()
audio.preload = 'metadata'

const currentId = ref(recall('current', null))
const playing = ref(false)
const time = ref(0)
const duration = ref(0)
const volume = ref(recall('volume', 0.8))
const shuffle = ref(recall('shuffle', false))
const repeat = ref(recall('repeat', 'all')) // all | one | off
const current = computed(() => all.value.find(s => s.id === currentId.value) ?? all.value[0])

let queue = [] // danh sách đang hiện lúc bấm phát
let past = []
let loadedId = null
let blobUrl = null

function prepare(song) {
	if (loadedId === song.id) return
	if (blobUrl) URL.revokeObjectURL(blobUrl)
	blobUrl = song.own ? URL.createObjectURL(files.get(song.id)) : null
	audio.src = blobUrl ?? song.src
	loadedId = song.id
	time.value = 0
	duration.value = song.duration ?? 0
}

async function play(song = current.value, list) {
	if (list) queue = list.map(s => s.id)
	if (loadedId && loadedId !== song.id) past.push(loadedId)
	currentId.value = song.id
	prepare(song)
	try {
		await audio.play()
	} catch (e) {
		if (e.name !== 'AbortError' && loadedId === song.id) say(`Không phát được “${song.title}”. Hãy thử lại hoặc chọn bài khác.`)
	}
}

const toggle = () => playing.value ? audio.pause() : play()

function order() {
	const kept = queue.map(id => all.value.find(s => s.id === id)).filter(Boolean)
	return kept.length ? kept : all.value
}

function next(auto = false) {
	const list = order()
	const at = list.findIndex(s => s.id === current.value.id)
	if (shuffle.value && list.length > 1) {
		const others = list.filter(s => s.id !== current.value.id)
		return play(others[Math.floor(Math.random() * others.length)])
	}
	if (auto === true && repeat.value === 'off' && at === list.length - 1) return
	const song = list[(at + 1) % list.length]
	if (song.id === loadedId) audio.currentTime = 0
	play(song)
}

function prev() {
	if (audio.currentTime > 3) return seek(0)
	let song
	while (past.length && !song) {
		const id = past.pop()
		song = all.value.find(s => s.id === id)
	}
	if (!song) {
		const list = order()
		const at = Math.max(0, list.findIndex(s => s.id === current.value.id))
		song = list[(at - 1 + list.length) % list.length]
	}
	const keep = [...past]
	play(song)
	past = keep
}

function seek(sec) {
	prepare(current.value)
	time.value = sec
	if (audio.readyState) audio.currentTime = sec
	else audio.addEventListener('loadedmetadata', () => { audio.currentTime = sec }, { once: true })
}

function cycleRepeat() {
	repeat.value = { all: 'one', one: 'off', off: 'all' }[repeat.value]
}

// Bài đang phát bị xoá: dừng lại, máy hát trở về bài đầu danh sách
function forget(id) {
	past = past.filter(x => x !== id)
	if (loadedId !== id) return
	audio.pause()
	audio.removeAttribute('src')
	loadedId = null
	currentId.value = null
	time.value = 0
}

audio.addEventListener('play', () => { playing.value = true })
audio.addEventListener('pause', () => { playing.value = false })
audio.addEventListener('timeupdate', () => { if (loadedId) time.value = audio.currentTime })
audio.addEventListener('durationchange', () => { if (Number.isFinite(audio.duration)) duration.value = audio.duration })
audio.addEventListener('ended', () => {
	if (repeat.value === 'one') { audio.currentTime = 0; play() } else next(true)
})

watch(volume, v => { audio.volume = v; remember('volume', v) }, { immediate: true })
watch(shuffle, v => remember('shuffle', v))
watch(repeat, v => remember('repeat', v))
watch(currentId, v => remember('current', v))
watch(current, song => { if (loadedId !== song.id) duration.value = song.duration ?? 0 }, { immediate: true })

// Nút phát trên màn hình khoá, tai nghe, bàn phím
if ('mediaSession' in navigator) {
	watch(current, s => {
		navigator.mediaSession.metadata = new MediaMetadata({ title: s.title, artist: s.artist, album: 'Góc nhạc của tôi' })
	}, { immediate: true })
	const actions = { play: () => play(), pause: () => audio.pause(), previoustrack: prev, nexttrack: () => next(), seekto: e => seek(e.seekTime) }
	for (const [name, fn] of Object.entries(actions)) {
		try { navigator.mediaSession.setActionHandler(name, fn) } catch { /* không hỗ trợ */ }
	}
}

export function usePlayer() {
	return { current, playing, time, duration, volume, shuffle, repeat, play, toggle, next, prev, seek, cycleRepeat, forget }
}
