export function clock(sec) {
	if (!Number.isFinite(sec)) return '–:––'
	const s = Math.max(0, Math.floor(sec))
	return `${Math.floor(s / 60)}:${String(s % 60).padStart(2, '0')}`
}

// Bỏ dấu để gõ "chieu mua" vẫn tìm ra "chiều mưa"
export const plain = s => s.normalize('NFD').replace(/\p{M}/gu, '').replace(/đ/gi, 'd').toLowerCase()
