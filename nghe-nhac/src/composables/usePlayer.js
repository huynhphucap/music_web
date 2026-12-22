import { computed, ref, watch } from 'vue'
import { recall, remember } from '../db.js'
import { useLibrary } from './useLibrary.js'

const { all, files, say, heard, pick } = useLibrary()
const FADE = 280 // ms, tiếng nhỏ dần rồi lớn dần khi đổi bài
const audio = new Audio()
audio.preload = 'none' // chỉ tải nhạc khi bấm nghe

const currentId = ref(recall('current', null))
const playing = ref(false)
const waiting = ref(false)
const time = ref(0)
const duration = ref(0)
const volume = ref(recall('volume', 0.8))
const shuffle = ref(recall('shuffle', false))
const repeat = ref(recall('repeat', 'all')) // all | one | off
const direction = ref(1) // 1 tới, -1 lùi: hiệu ứng chuyển bìa trượt theo hướng này
const current = computed(() => all.value.find(s => s.id === currentId.value) ?? all.value[0])

const base = ref([]) // thứ tự gốc của danh sách đang nghe
const queue = ref([]) // thứ tự thật sự phát (đã trộn nếu bật ngẫu nhiên)
let loadedId = null
let blobUrl = null
let turn = 0 // mỗi lần đổi bài tăng 1; lượt cũ còn dở thì tự bỏ
let fading

function mix(ids, first) {
	const rest = ids.filter(id => id !== first)
	for (let i = rest.length - 1; i > 0; i--) {
		const j = Math.floor(Math.random() * (i + 1));
		[rest[i], rest[j]] = [rest[j], rest[i]]
	}
	return [first, ...rest]
}

function setQueue(ids) {
	base.value = ids
	queue.value = shuffle.value ? mix(ids, currentId.value) : ids
}

const order = computed(() => {
	const kept = pick(queue.value)
	return kept.length ? kept : all.value
})
const place = computed(() => order.value.findIndex(s => s.id === current.value.id))
const upcoming = computed(() => {
	const after = order.value.slice(place.value + 1)
	return (repeat.value === 'off' ? after : [...after, ...order.value.slice(0, Math.max(0, place.value))]).slice(0, 6)
})

// setTimeout thay cho requestAnimationFrame để vẫn chạy khi thẻ bị ẩn
function fade(to, ms) {
	clearTimeout(fading)
	const from = audio.volume
	const start = performance.now()
	return new Promise(done => {
		const step = () => {
			const p = document.hidden ? 1 : Math.min(1, (performance.now() - start) / ms)
			audio.volume = from + (to - from) * p
			if (p < 1) fading = setTimeout(step, 20)
			else done()
		}
		step()
	})
}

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
	const mine = ++turn
	const change = loadedId !== song.id
	const from = order.value.findIndex(s => s.id === currentId.value)
	currentId.value = song.id
	if (list) setQueue(list.map(s => s.id))
	else if (!queue.value.includes(song.id)) setQueue(all.value.map(s => s.id))
	if (list && change) direction.value = order.value.findIndex(s => s.id === song.id) < from ? -1 : 1
	if (change && !audio.paused) {
		await fade(0, FADE)
		if (mine !== turn) return
	}
	prepare(song)
	try {
		if (change) audio.volume = 0
		await audio.play()
		if (mine !== turn) return
		fade(volume.value, change ? FADE : 120)
		if (change) heard(song.id)
	} catch (e) {
		if (mine !== turn) return
		audio.volume = volume.value
		waiting.value = false
		if (e.name !== 'AbortError') say(`Không phát được “${song.title}”. Hãy thử lại hoặc chọn bài khác.`)
	}
}

function pause() {
	turn++
	clearTimeout(fading)
	audio.pause()
	audio.volume = volume.value
}

const toggle = () => playing.value ? pause() : play()

function step(by) {
	direction.value = by
	const n = order.value.length
	const song = order.value[(Math.max(0, place.value) + by + n) % n]
	if (song.id === loadedId) audio.currentTime = 0
	play(song)
}

const next = () => step(1)
const prev = () => audio.currentTime > 3 && loadedId === current.value.id ? seek(0) : step(-1)

function seek(sec) {
	prepare(current.value)
	time.value = sec
	if (audio.readyState) audio.currentTime = sec
	else {
		const id = loadedId
		audio.addEventListener('loadedmetadata', () => { if (loadedId === id) audio.currentTime = sec }, { once: true })
		audio.preload = 'metadata'
	}
}

function toggleShuffle() {
	shuffle.value = !shuffle.value
	setQueue(base.value.length ? base.value : all.value.map(s => s.id))
}

function cycleRepeat() {
	repeat.value = { all: 'one', one: 'off', off: 'all' }[repeat.value]
}

// Bài đang phát bị xoá: dừng lại, trở về bài đầu danh sách
function forget(id) {
	if (loadedId !== id) return
	pause()
	loadedId = null
	audio.removeAttribute('src')
	currentId.value = null
	time.value = 0
}

audio.addEventListener('play', () => { playing.value = true })
audio.addEventListener('pause', () => { playing.value = false })
audio.addEventListener('waiting', () => { waiting.value = true })
audio.addEventListener('playing', () => { waiting.value = false })
audio.addEventListener('timeupdate', () => { if (loadedId === current.value.id) time.value = audio.currentTime })
audio.addEventListener('durationchange', () => { if (Number.isFinite(audio.duration)) duration.value = audio.duration })
audio.addEventListener('ended', () => {
	if (repeat.value === 'one') { audio.currentTime = 0; play() }
	else if (repeat.value === 'all' || place.value < order.value.length - 1) next()
})

watch(volume, v => { clearTimeout(fading); audio.volume = v; remember('volume', v) }, { immediate: true })
watch(shuffle, v => remember('shuffle', v))
watch(repeat, v => remember('repeat', v))
watch(currentId, v => remember('current', v))
watch(current, song => {
	if (loadedId === song.id) return
	time.value = 0
	duration.value = song.duration ?? 0
}, { immediate: true })

// Nút phát trên màn hình khoá, tai nghe, bàn phím
if ('mediaSession' in navigator) {
	watch(current, s => {
		navigator.mediaSession.metadata = new MediaMetadata({
			title: s.title, artist: s.artist, album: 'Góc nhạc của tôi',
			artwork: s.cover ? [{ src: new URL(s.cover, location.href).href, sizes: 'any', type: 'image/svg+xml' }] : [],
		})
	}, { immediate: true })
	const actions = { play: () => play(), pause, previoustrack: prev, nexttrack: next, seekto: e => seek(e.seekTime) }
	for (const [name, fn] of Object.entries(actions)) {
		try { navigator.mediaSession.setActionHandler(name, fn) } catch { /* không hỗ trợ */ }
	}
}

export function usePlayer() {
	return { current, playing, waiting, time, duration, volume, shuffle, repeat, direction, upcoming, play, toggle, next, prev, seek, toggleShuffle, cycleRepeat, forget }
}
