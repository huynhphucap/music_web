import { computed, reactive, ref, watch } from 'vue'
import { moods, songs as builtIn } from '../songs.js'
import { loadSongs, recall, remember, removeSong, saveSong } from '../db.js'

const COLORS = ['#2f7f9e', '#e8354a', '#5d9a3c', '#d6408f', '#7a62c9', '#ef7d22']
const LICENSE = 'File của bạn, chỉ ở máy này'

const own = ref([])
const liked = reactive(new Set(recall('liked', [])))
const recent = ref(recall('recent', [])) // id, mới nhất trước
const playlists = ref(recall('playlists', [])) // { id, name, songs: [id] }
const owner = ref(recall('owner', '')) // tên hiện trong lời chào, chỉ lưu ở máy này
const notes = reactive(recall('notes', {})) // id -> vì sao thích bài đó
const notice = ref(null) // { text, undo? }
const files = new Map() // id -> Blob; để ngoài reactive vì IndexedDB không lưu được Proxy
let timer

const all = computed(() => [...own.value, ...builtIn])
const byId = computed(() => new Map(all.value.map(s => [s.id, s])))
const pick = ids => ids.map(id => byId.value.get(id)).filter(Boolean)

watch(owner, v => remember('owner', v))
watch(notes, v => remember('notes', v))
watch(playlists, v => remember('playlists', v), { deep: true })

// Mọi danh sách đều có cùng một dạng để dùng chung một màn hình
function collection(id) {
	if (id === 'songs') return { id, name: 'Tất cả bài hát', note: 'Mọi thứ trong góc nhạc này', songs: all.value }
	if (id === 'liked') return { id, name: 'Bài hát yêu thích', note: 'Những bài bạn đã thả tim', songs: all.value.filter(s => liked.has(s.id)) }
	if (id === 'own') return { id, name: 'Nhạc tôi thêm', note: 'Chỉ nằm trong trình duyệt trên máy này', songs: own.value }
	const list = moods.find(m => m.id === id) ?? playlists.value.find(p => p.id === id)
	return list && { ...list, note: list.note ?? 'Danh sách phát của bạn', editable: !list.note, songs: pick(list.songs) }
}

function heard(id) {
	recent.value = [id, ...recent.value.filter(x => x !== id)].slice(0, 12)
	remember('recent', recent.value)
}

function createPlaylist(name, songs = []) {
	const id = 'pl-' + Date.now().toString(36)
	playlists.value.push({ id, name: name || `Danh sách ${playlists.value.length + 1}`, songs })
	return id
}

function toggleInPlaylist(id, songId) {
	const p = playlists.value.find(x => x.id === id)
	p.songs = p.songs.includes(songId) ? p.songs.filter(x => x !== songId) : [...p.songs, songId]
}

function renamePlaylist(id, name) {
	playlists.value.find(x => x.id === id).name = name
}

// Bỏ bài khỏi một danh sách phát; bài vẫn còn trong thư viện
function dropFromPlaylist(id, song) {
	const list = playlists.value.find(x => x.id === id)
	const at = list.songs.indexOf(song.id)
	if (at < 0) return
	list.songs.splice(at, 1)
	say(`Đã bỏ “${song.title}” khỏi “${list.name}”.`, () => {
		list.songs.splice(at, 0, song.id)
		notice.value = null
	})
}

function deletePlaylist(id) {
	const at = playlists.value.findIndex(x => x.id === id)
	const [gone] = playlists.value.splice(at, 1)
	say(`Đã xoá danh sách “${gone.name}”.`, () => {
		playlists.value.splice(at, 0, gone)
		notice.value = null
	})
}

function say(text, undo) {
	clearTimeout(timer)
	notice.value = { text, undo }
	timer = setTimeout(() => { notice.value = null }, 7000)
}

function writeNote(id, text) {
	if (text) notes[id] = text
	else delete notes[id]
}

function toggleLike(id) {
	liked.has(id) ? liked.delete(id) : liked.add(id)
	remember('liked', [...liked])
}

function readDuration(file) {
	return new Promise((ok, fail) => {
		const a = new Audio()
		const url = URL.createObjectURL(file)
		const done = fn => { clearTimeout(t); URL.revokeObjectURL(url); fn() }
		const t = setTimeout(() => done(fail), 10000)
		a.onloadedmetadata = () => { const d = a.duration; done(() => ok(d)) }
		a.onerror = () => done(fail)
		a.src = url
	})
}

const record = song => ({ ...song, file: files.get(song.id) })

async function store(song) {
	try { await saveSong(record(song)); return true } catch { return false }
}

async function load() {
	try {
		const rows = await loadSongs()
		rows.sort((a, b) => b.added - a.added)
		own.value = rows.map(({ file, ...song }) => (files.set(song.id, file), song))
	} catch { /* không có IndexedDB: vẫn nghe được nhạc có sẵn */ }
}

async function add(list) {
	const bad = []
	let good = 0, saved = true
	for (const file of list) {
		let duration
		try { duration = await readDuration(file) } catch { bad.push(file.name); continue }
		const name = file.name.replace(/\.[^.]+$/, '').replace(/_/g, ' ').trim()
		const cut = name.indexOf(' - ')
		const song = {
			id: 'own-' + Date.now().toString(36) + Math.random().toString(36).slice(2, 7),
			title: cut > 0 ? name.slice(cut + 3) : name,
			artist: cut > 0 ? name.slice(0, cut) : 'Chưa rõ nghệ sĩ',
			color: COLORS[own.value.length % COLORS.length],
			license: LICENSE, own: true, added: Date.now(),
			duration: Number.isFinite(duration) ? duration : null,
		}
		files.set(song.id, file)
		own.value.unshift(song)
		good++
		saved = await store(song) && saved
	}
	const parts = []
	if (good) parts.push(`Đã thêm ${good} bài.`)
	if (good && !saved) parts.push('Trình duyệt không cho lưu, nên bài sẽ mất khi đóng trang.')
	if (bad.length) parts.push(`Không đọc được: ${bad.join(', ')}. Hãy thử file MP3, WAV hoặc M4A.`)
	if (parts.length) say(parts.join(' '))
}

async function edit(song, title, artist) {
	Object.assign(song, { title, artist })
	if (!await store(song)) say('Chưa lưu được tên mới vào trình duyệt.')
}

async function remove(song) {
	const at = own.value.findIndex(s => s.id === song.id)
	if (at < 0) return
	own.value.splice(at, 1)
	try { await removeSong(song.id) } catch { /* bài chưa từng được lưu */ }
	say(`Đã xoá “${song.title}”.`, () => {
		own.value.splice(at, 0, song)
		store(song)
		notice.value = null
	})
}

export function useLibrary() {
	return {
		owner, notes, writeNote,
		all, recent, playlists, pick, collection, heard,
		createPlaylist, toggleInPlaylist, renamePlaylist, deletePlaylist, dropFromPlaylist,
		own, liked, notice, files, load, add, edit, remove, toggleLike, say,
	}
}
