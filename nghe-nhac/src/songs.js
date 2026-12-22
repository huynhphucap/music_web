// Nhạc có sẵn. File nằm trong public/nhac, sinh ra từ tools/tao_nhac.py.
// Thêm bài: chép mp3 vào public/nhac, bìa vuông vào public/bia, rồi thêm một dòng ở đây.
// `color` là màu chủ đạo của bìa: cả giao diện đổi tông theo màu này khi bài được phát.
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
].map(s => ({ ...s, src: `./nhac/${s.id}.mp3`, cover: `./bia/${s.id}.svg` }))

// Tuyển tập theo tâm trạng. `from`–`to`: khung giờ tuyển tập được giới thiệu ở đầu trang.
export const moods = [
	{ id: 'mood-sang', name: 'Sáng nắng lên', note: 'Tiếng dây gảy trong trẻo cho một ngày mới', from: 5, to: 11, songs: ['gio-qua-dong', 'beethoven-hoan-ca', 'bach-prelude-do-truong'] },
	{ id: 'mood-mua', name: 'Chiều bên cửa sổ', note: 'Lo-fi, piano và một tách trà còn nóng', from: 11, to: 18, songs: ['hien-nha-chieu-mua', 'ngon-den-khuya', 'bach-prelude-do-truong'] },
	{ id: 'mood-pho', name: 'Phố đã lên đèn', note: 'Nhịp synth cho chuyến về muộn', from: 18, to: 22, songs: ['chuyen-xe-dem', 'hien-nha-chieu-mua', 'ngon-den-khuya'] },
	{ id: 'mood-ngu', name: 'Trước khi ngủ', note: 'Hộp nhạc nhỏ, đèn vặn thấp', from: 22, to: 29, songs: ['ngu-ngoan', 'dem-thanh-vo-cung', 'ngon-den-khuya'] },
	{ id: 'mood-codien', name: 'Cổ điển châu Âu', note: 'Bach, Beethoven và Gruber, phối lại từ đầu', songs: ['bach-prelude-do-truong', 'beethoven-hoan-ca', 'dem-thanh-vo-cung'] },
]
