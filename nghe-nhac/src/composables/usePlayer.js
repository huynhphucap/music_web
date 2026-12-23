import { computed, nextTick, ref, shallowRef, watch } from 'vue'
import { recall, remember } from '../db.js'
import { useLibrary } from './useLibrary.js'
import { youtube } from '../youtube.js'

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
const video = shallowRef(null) // bài YouTube đang mở khung video, null khi nghe file nhạc
const videoBox = shallowRef(null)
const trouble = ref('') // lời nhắn dưới khung video
let auto = false // bài này tự chuyển tới chứ không phải người dùng chọn
let misses = 0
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
	auto = false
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
	if (song.yt) return playVideo(song, change, mine)
	closeVideo()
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

async function playVideo(song, change, mine) {
	audio.pause()
	video.value = song
	if (change) {
		loadedId = song.id
		time.value = duration.value = 0
		trouble.value = ''
		waiting.value = true
	}
	try {
		await nextTick()
		await youtube.create(videoBox.value, videoEvents)
	} catch {
		if (mine === turn) videoFailed('Không kết nối được tới YouTube. Hãy kiểm tra mạng hoặc tiện ích chặn quảng cáo.')
		return
	}
	if (mine !== turn) return
	youtube.volume(volume.value)
	// Lần trước lỗi thì khung chưa có đúng video, phải nạp lại
	if (change || trouble.value || youtube.id() !== song.yt) youtube.load(song.yt)
	else youtube.play()
	trouble.value = ''
	if (change) heard(song.id)
}

function closeVideo() {
	if (!video.value) return
	youtube.stop()
	video.value = null
	trouble.value = ''
	playing.value = waiting.value = false
}

// Nút tắt video: dừng hẳn, lần sau bấm phát thì video chạy lại từ đầu
function dismissVideo() {
	turn++
	closeVideo()
	loadedId = null
	time.value = duration.value = 0
}

function videoFailed(text) {
	playing.value = waiting.value = false
	// Đang nghe nối tiếp thì bỏ qua bài lỗi, nhưng không nhảy mãi khi mất mạng
	if (auto && ++misses < 4) {
		say(`Đã bỏ qua “${video.value.title}” vì không phát được ở đây.`)
		step(1)
		auto = true
	} else trouble.value = text
}

const videoEvents = {
	state(s) { // -1 chưa bắt đầu, 0 hết, 1 đang phát, 2 dừng, 3 đang tải, 5 sẵn sàng
		if (!video.value) return
		if (s === 1) { misses = 0; trouble.value = ''; duration.value = youtube.duration() }
		if (s === 1 || s === 3) playing.value = true
		if (s === 0 || s === 2) playing.value = false
		waiting.value = s === 3
		if (s === 0) ended()
	},
	error(code) {
		if (!video.value) return
		videoFailed(code === 100 ? 'Video này đã bị gỡ hoặc để riêng tư.' : 'Video này không cho phát ngoài YouTube. Bấm “Mở trên YouTube” để nghe.')
	},
	blocked() {
		playing.value = waiting.value = false
		trouble.value = 'Trình duyệt chặn tự phát. Hãy bấm nút phát ngay trên video.'
	},
}

setInterval(() => { if (video.value && playing.value) time.value = youtube.time() }, 400)

function pause() {
	turn++
	if (video.value) {
		playing.value = waiting.value = false
		return youtube.pause()
	}
	clearTimeout(fading)
	audio.pause()
	audio.volume = volume.value
}

const toggle = () => playing.value ? pause() : play()

function step(by) {
	direction.value = by
	const n = order.value.length
	const song = order.value[(Math.max(0, place.value) + by + n) % n]
	if (song.id === loadedId) song.yt ? youtube.seek(0) : audio.currentTime = 0
	play(song)
}

const next = () => step(1)
const prev = () => time.value > 3 && loadedId === current.value.id ? seek(0) : step(-1)

function seek(sec) {
	if (current.value.yt) {
		if (video.value && duration.value) { time.value = sec; youtube.seek(sec) }
		return
	}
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

audio.addEventListener('play', () => { if (!video.value) playing.value = true })
audio.addEventListener('pause', () => { if (!video.value) playing.value = false })
audio.addEventListener('waiting', () => { if (!video.value) waiting.value = true })
audio.addEventListener('playing', () => { if (!video.value) waiting.value = false })
audio.addEventListener('timeupdate', () => { if (!video.value && loadedId === current.value.id) time.value = audio.currentTime })
audio.addEventListener('durationchange', () => { if (!video.value && Number.isFinite(audio.duration)) duration.value = audio.duration })
audio.addEventListener('ended', ended)

function ended() {
	if (repeat.value === 'one') { video.value ? youtube.seek(0) : audio.currentTime = 0; play() }
	else if (repeat.value === 'all' || place.value < order.value.length - 1) { next(); auto = true }
}

watch(volume, v => { clearTimeout(fading); audio.volume = v; youtube.volume(v); remember('volume', v) }, { immediate: true })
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

// Giây hiện tại, mịn hơn `time`; dùng cho sóng nhạc
const position = () => video.value ? youtube.time() : audio.currentTime

export function usePlayer() {
	return { position, dismissVideo, video, videoBox, trouble, current, playing, waiting, time, duration, volume, shuffle, repeat, direction, upcoming, play, toggle, next, prev, seek, toggleShuffle, cycleRepeat, forget }
}
