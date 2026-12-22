// Nhạc có sẵn. File nằm trong public/nhac, sinh ra từ tools/tao_nhac.py.
// Thêm bài: chép file mp3 vào public/nhac rồi thêm một dòng ở đây.
const OWN = 'Sáng tác riêng, CC0'
const PD = 'Phạm vi công cộng, bản thu tự tạo'

export const songs = [
	{ id: 'hien-nha-chieu-mua', title: 'Hiên nhà chiều mưa', artist: 'Lo-fi, tiếng mưa', color: '#2f7f9e', license: OWN, duration: 120 },
	{ id: 'ngon-den-khuya', title: 'Ngọn đèn khuya', artist: 'Piano độc tấu', color: '#e8354a', license: OWN, duration: 119 },
	{ id: 'gio-qua-dong', title: 'Gió qua đồng', artist: 'Dây gảy, ngũ cung', color: '#5d9a3c', license: OWN, duration: 113 },
	{ id: 'chuyen-xe-dem', title: 'Chuyến xe đêm', artist: 'Synth, trống máy', color: '#d6408f', license: OWN, duration: 119 },
	{ id: 'ngu-ngoan', title: 'Ngủ ngoan', artist: 'Hộp nhạc', color: '#7a62c9', license: OWN, duration: 90 },
	{ id: 'dem-thanh-vo-cung', title: 'Đêm thánh vô cùng', artist: 'Franz Xaver Gruber, 1818', color: '#3563b8', license: PD, duration: 156 },
	{ id: 'bach-prelude-do-truong', title: 'Prelude Đô trưởng, BWV 846', artist: 'Johann Sebastian Bach, 1722', color: '#a85a2a', license: PD, duration: 132 },
	{ id: 'beethoven-hoan-ca', title: 'Khải hoàn ca', artist: 'Ludwig van Beethoven, 1824', color: '#ef7d22', license: PD, duration: 119 },
].map(s => ({ ...s, src: `./nhac/${s.id}.mp3` }))
