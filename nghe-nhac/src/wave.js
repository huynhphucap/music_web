// Sóng nhạc: 8 dải tần, 12 khung mỗi giây. Bài có sẵn đọc file tính trước (tools/tao_nhip.py),
// file của người dùng thì tính tại chỗ. Không nối Web Audio vào thẻ <audio>, để iPhone vẫn phát khi khoá màn hình.
export const BANDS = 8
export const FPS = 12
const RATE = 16000
const EDGES = [120, 220, 380, 640, 1100, 1900, 3400, 7500]

async function measure(file) {
	if (file.size > 25e6) return null // file quá lớn: giải mã tốn bộ nhớ, dùng sóng mô phỏng
	const sound = await new OfflineAudioContext(1, 1, RATE).decodeAudioData(await file.arrayBuffer())
	const x = sound.getChannelData(0)
	const hop = RATE / FPS
	const frames = Math.floor(x.length / hop)
	const sum = new Float32Array(frames * BANDS)
	const pass = EDGES.map(hz => 1 - Math.exp(-2 * Math.PI * hz / RATE))
	const low = new Float32Array(BANDS)
	for (let f = 0; f < frames; f++) {
		for (let i = Math.floor(f * hop), end = Math.floor((f + 1) * hop); i < end; i++) {
			let before = 0
			for (let b = 0; b < BANDS; b++) {
				low[b] += pass[b] * (x[i] - low[b])
				sum[f * BANDS + b] += (low[b] - before) ** 2
				before = low[b]
			}
		}
		if (f % 400 === 399) await new Promise(ok => setTimeout(ok)) // nhường cho giao diện
	}
	const top = new Float32Array(BANDS)
	sum.forEach((v, i) => { top[i % BANDS] = Math.max(top[i % BANDS], v) })
	return Uint8Array.from(sum, (v, i) => 255 * Math.min(1, (v / (top[i % BANDS] || 1)) ** .55))
}

export async function loadWave(song, file) {
	try {
		if (song.yt) return null
		if (song.own) return file ? await measure(file) : null
		const res = await fetch(`./nhip/${song.id}.bin`)
		return res.ok ? new Uint8Array(await res.arrayBuffer()) : null
	} catch { return null }
}

// Độ cao 0..1 của dải `band` tại giây `sec`; không có dữ liệu thì mô phỏng
export function level(wave, sec, band) {
	if (!wave) return .3 + .22 * Math.sin(sec * 5.1 + band * 1.7) + .2 * Math.sin(sec * 2.3 - band * 2.9) + .16 * Math.sin(sec * 9.7 + band)
	const at = sec * FPS
	const f = Math.floor(at)
	const a = wave[f * BANDS + band] ?? 0
	const b = wave[(f + 1) * BANDS + band] ?? a
	return (a + (b - a) * (at - f)) / 255
}
