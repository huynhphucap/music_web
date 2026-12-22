// Kho nhạc của người dùng: lưu trong IndexedDB của chính trình duyệt, không gửi đi đâu.
let opening

function open() {
	return opening ??= new Promise((ok, fail) => {
		const r = indexedDB.open('goc-nhac', 1)
		r.onupgradeneeded = () => r.result.createObjectStore('songs', { keyPath: 'id' })
		r.onsuccess = () => ok(r.result)
		r.onerror = () => fail(r.error)
	})
}

async function run(mode, fn) {
	const db = await open()
	return new Promise((ok, fail) => {
		const tx = db.transaction('songs', mode)
		const req = fn(tx.objectStore('songs'))
		tx.oncomplete = () => ok(req.result)
		tx.onerror = tx.onabort = () => fail(tx.error)
	})
}

export const loadSongs = () => run('readonly', s => s.getAll())
export const saveSong = song => run('readwrite', s => s.put(song))
export const removeSong = id => run('readwrite', s => s.delete(id))

export function remember(key, value) {
	try { localStorage.setItem('goc-nhac:' + key, JSON.stringify(value)) } catch { /* trình duyệt chặn lưu */ }
}

export function recall(key, fallback) {
	try { return JSON.parse(localStorage.getItem('goc-nhac:' + key)) ?? fallback } catch { return fallback }
}
