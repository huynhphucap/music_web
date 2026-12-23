// Nhạc có sẵn. File nằm trong public/nhac, sinh ra từ tools/tao_nhac.py.
// Thêm bài: chép mp3 vào public/nhac, bìa vuông vào public/bia, rồi thêm một dòng ở đây.
// `color` là màu chủ đạo của bìa: cả giao diện đổi tông theo màu này khi bài được phát.
import more from './songs-more.json' // 100 bài, sinh ra từ tools/tao_them.py
import hits from './songs-youtube.json' // chỉ có mã video; nhạc phát thẳng từ YouTube, không chép về

const OWN = 'Sáng tác riêng, CC0'
const PD = 'Phạm vi công cộng'

export const songs = [
	{ id: 'hien-nha-chieu-mua', title: 'Hiên nhà chiều mưa', artist: 'Lo-fi, tiếng mưa', color: '#2f7f9e', license: OWN, duration: 120 },
	{ id: 'ngon-den-khuya', title: 'Ngọn đèn khuya', artist: 'Piano độc tấu', color: '#e8354a', license: OWN, duration: 119 },
	{ id: 'gio-qua-dong', title: 'Gió qua đồng', artist: 'Dây gảy, ngũ cung', color: '#5d9a3c', license: OWN, duration: 113 },
	{ id: 'chuyen-xe-dem', title: 'Chuyến xe đêm', artist: 'Synth, trống máy', color: '#d6408f', license: OWN, duration: 119 },
	{ id: 'ngu-ngoan', title: 'Ngủ ngoan', artist: 'Hộp nhạc', color: '#7a62c9', license: OWN, duration: 90 },
	{ id: 'dem-thanh-vo-cung', title: 'Đêm thánh vô cùng', artist: 'Franz Xaver Gruber, 1818', color: '#3563b8', license: PD, duration: 156 },
	{ id: 'bach-prelude-do-truong', title: 'Prelude Đô trưởng, BWV 846', artist: 'Johann Sebastian Bach, 1722', color: '#a85a2a', license: PD, duration: 132 },
	{ id: 'beethoven-hoan-ca', title: 'Khải hoàn ca', artist: 'Ludwig van Beethoven, 1824', color: '#ef7d22', license: PD, duration: 119 },
	...more.map(({ own, groups, ...s }) => ({ ...s, license: own ? OWN : PD })),
	...hits.map(({ groups, ...s }) => ({ ...s, license: 'Phát từ YouTube' })),
].map(s => ({ ...s, src: s.yt ? null : `./nhac/${s.id}.mp3`, cover: `./bia/${s.id}.svg` }))

// Tuyển tập theo tâm trạng. `from`–`to`: khung giờ tuyển tập được giới thiệu ở đầu trang.
// `songs` là các bài đứng đầu; bài trong songs-more.json tự vào tuyển tập theo `groups`.
const mood = (key, name, note, songs, from, to) => ({
	id: 'mood-' + key, name, note, from, to, scene: SCENE[key] ?? 'glow',
	songs: [...songs, ...[...more, ...hits].filter(s => s.groups.includes(key)).map(s => s.id)],
})

// Hiệu ứng nền của từng tuyển tập (MoodScene.vue)
const SCENE = { mua: 'rain', ngu: 'star', giangsinh: 'snow', dongque: 'petal', danca: 'petal', pho: 'star' }

export const moods = [
	mood('hit', 'Nhạc trẻ đang hot', 'V-pop nổi bật, phát từ kênh YouTube của nghệ sĩ', []),
	mood('remix', 'Remix và nhạc TikTok', 'Những bản quậy, bài gây bão TikTok, phát từ YouTube', []),
	mood('sang', 'Sáng nắng lên', 'Tiếng dây gảy trong trẻo cho một ngày mới', ['gio-qua-dong', 'beethoven-hoan-ca', 'bach-prelude-do-truong'], 5, 11),
	mood('mua', 'Chiều bên cửa sổ', 'Lo-fi, piano và một tách trà còn nóng', ['hien-nha-chieu-mua', 'ngon-den-khuya'], 11, 18),
	mood('pho', 'Phố đã lên đèn', 'Nhịp synth cho chuyến về muộn', ['chuyen-xe-dem'], 18, 22),
	mood('ngu', 'Trước khi ngủ', 'Hộp nhạc nhỏ, đèn vặn thấp', ['ngu-ngoan', 'dem-thanh-vo-cung'], 22, 29),
	mood('cafe', 'Quán nhỏ góc phố', 'Bossa nhẹ, ghế mây và nắng ngoài hiên', []),
	mood('hoc', 'Tập trung', 'Nhịp chậm, không lời, để đầu óc yên', []),
	mood('dongque', 'Ngũ cung Á Đông', 'Dây gảy, đèn lồng và mặt nước', ['gio-qua-dong']),
	mood('codien', 'Cổ điển châu Âu', 'Từ Bach tới Satie, phối lại từ đầu', ['bach-prelude-do-truong', 'beethoven-hoan-ca']),
	mood('danca', 'Dân ca khắp nơi', 'Arirang, Sakura, Greensleeves và bạn bè', []),
	mood('giangsinh', 'Giáng sinh', 'Chuông, tuyết và những giai điệu cũ', ['dem-thanh-vo-cung']),
]

// Bài thuộc nhiều tuyển tập thì lấy hiệu ứng rõ nét nhất
const scenes = new Map()
for (const kind of ['glow', 'petal', 'star', 'rain', 'snow'])
	for (const m of moods) if (m.scene === kind) for (const id of m.songs) scenes.set(id, kind)
export const sceneOf = id => scenes.get(id) ?? 'glow'
