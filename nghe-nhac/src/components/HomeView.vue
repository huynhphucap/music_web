<script setup>
import { computed, nextTick, ref } from 'vue'
import AppIcon from './AppIcon.vue'
import CoverArt from './CoverArt.vue'
import CoverFan from './CoverFan.vue'
import MoodScene from './MoodScene.vue'
import SongCard from './SongCard.vue'
import { moods } from '../songs.js'
import { useLibrary } from '../composables/useLibrary.js'
import { useMotion } from '../composables/useMotion.js'
import { usePlayer } from '../composables/usePlayer.js'

defineEmits(['menu'])
const { motion } = useMotion()
const { owner, notes, liked, all, recent, pick, collection } = useLibrary()
const { current, playing, play, toggle } = usePlayer()

const date = new Date()
const now = date.getHours()
const hour = now < 5 ? now + 24 : now
const hello = hour < 11 ? 'Chào buổi sáng' : hour < 18 ? 'Chào buổi chiều' : hour < 22 ? 'Chào buổi tối' : 'Khuya rồi'
const noel = date.getMonth() === 11 && date.getDate() >= 20 && date.getDate() <= 26
const pickOfNow = collection(noel ? 'mood-giangsinh' : moods.find(m => hour >= m.from && hour < m.to).id)
const collections = moods.map(m => collection(m.id))
const lately = ref(recent.value) // chốt lúc mở trang để kệ không nhảy khi đang bấm

// Mỗi ngày một thứ tự khác, trong ngày thì giữ nguyên
const day = date.toDateString()
const rank = id => [...day + id].reduce((h, c) => Math.imul(h ^ c.charCodeAt(0), 16777619), 2166136261) >>> 0
const today = computed(() => all.value.filter(s => !s.yt).sort((a, b) => rank(a.id) - rank(b.id)).slice(0, 14))

// Bài hát của ngày: ưu tiên bài đã thả tim, chốt lúc mở trang
const own = all.value.filter(s => liked.has(s.id))
const songOfDay = (own.length > 2 ? own : all.value.filter(s => !s.yt)).reduce((a, b) => rank('d' + b.id) < rank('d' + a.id) ? b : a)

const naming = ref(false)
const name = ref('')
const field = ref(null)
async function startNaming() {
	name.value = owner.value
	naming.value = true
	await nextTick()
	field.value.focus()
}
function saveName() {
	owner.value = name.value.trim()
	naming.value = false
}

const hot = ['mood-hit', 'mood-remix'].map(id => collection(id))
const more = ['mood-mua', 'mood-cafe', 'mood-danca'].map(id => collection(id))

const shelf = m => ({ id: m.id, name: m.name, link: '#' + m.id, songs: m.songs.slice(0, 12) })
const shelves = computed(() => [
	...hot.map(shelf),
	{ id: 'all', name: 'Dành cho bạn', link: '#songs', songs: today.value },
	{ id: 'recent', name: 'Vừa nghe gần đây', songs: pick(lately.value) },
	...more.map(shelf),
].filter(s => s.songs.length))

const press = (song, list) => song.id === current.value.id ? toggle() : play(song, list)
const slide = (e, by) => {
	const row = e.currentTarget.closest('section').querySelector('ul')
	row.scrollBy({ left: by * row.clientWidth * .8, behavior: 'smooth' })
}
</script>

<template>
	<div>
		<section class="hero tone" :style="{ '--c': pickOfNow.songs[0].color }">
			<MoodScene :kind="pickOfNow.scene" />
			<div>
				<form v-if="naming" @submit.prevent="saveName" @keydown.esc="naming = false">
					<input id="owner" ref="field" v-model="name" aria-label="Tên của bạn" placeholder="Tên của bạn" maxlength="30">
					<button class="solid">Lưu</button>
				</form>
				<p v-else>{{ hello }}{{ owner ? `, ${owner}` : '' }} <button type="button" class="rename" @click="startNaming">{{ owner ? 'Đổi tên' : 'Thêm tên bạn' }}</button></p>
				<h1>{{ pickOfNow.name }}</h1>
				<p>{{ pickOfNow.note }}</p>
				<div class="cta">
					<button type="button" class="solid" @click="play(pickOfNow.songs[0], pickOfNow.songs)"><AppIcon name="play" />Nghe ngay</button>
					<a class="ghost" :href="'#' + pickOfNow.id">Xem {{ pickOfNow.songs.length }} bài</a>
				</div>
			</div>
			<CoverFan :songs="pickOfNow.songs" />
		</section>

		<section class="day tone" :style="{ '--c': songOfDay.color }">
			<CoverArt :cover="songOfDay.cover" :name="songOfDay.title" :color="songOfDay.color" />
			<div>
				<h2>Bài hát của ngày</h2>
				<b>{{ songOfDay.title }}</b>
				<p>{{ songOfDay.artist }}</p>
				<blockquote v-if="notes[songOfDay.id]">{{ notes[songOfDay.id] }}</blockquote>
				<div class="cta">
					<button type="button" class="solid" @click="press(songOfDay, [songOfDay, ...today.filter(s => s.id !== songOfDay.id)])"><AppIcon :name="songOfDay.id === current.id && playing ? 'pause' : 'play'" />{{ songOfDay.id === current.id && playing ? 'Tạm dừng' : 'Nghe bài này' }}</button>
					<button type="button" class="ghost" @click="$emit('menu', songOfDay)">{{ notes[songOfDay.id] ? 'Sửa ghi chú' : 'Viết ghi chú' }}</button>
				</div>
			</div>
		</section>

		<section v-for="shelf in shelves" :key="shelf.id" class="shelf">
			<header>
				<h2>{{ shelf.name }}</h2>
				<a v-if="shelf.link" :href="shelf.link">Hiện tất cả</a>
				<button type="button" class="icon" aria-label="Lùi lại" @click="slide($event, -1)"><AppIcon name="left" /></button>
				<button type="button" class="icon" aria-label="Xem tiếp" @click="slide($event, 1)"><AppIcon name="right" /></button>
			</header>
			<ul>
				<SongCard v-for="s in shelf.songs" :key="s.id" :song="s" :active="s.id === current.id" :playing="playing" @play="press(s, shelf.songs)" />
			</ul>
		</section>

		<section class="moods">
			<h2>Chọn theo tâm trạng</h2>
			<div>
				<a v-for="m in collections" :key="m.id" class="tone" :href="'#' + m.id" :style="{ '--c': m.songs[0].color }">
					<CoverFan :songs="m.songs" />
					<b>{{ m.name }}</b>
					<span>{{ m.songs.length }} bài. {{ m.note }}</span>
				</a>
			</div>
		</section>

		<footer>
			<button type="button" class="chip" :aria-pressed="motion" @click="motion = !motion"><AppIcon :name="motion ? 'pause' : 'play'" />{{ motion ? 'Tắt hiệu ứng chuyển động' : 'Bật hiệu ứng chuyển động' }}</button>
			<h2>Nguồn nhạc</h2>
			<p>Các bài sáng tác riêng do máy tính soạn và tổng hợp âm thanh, phát hành theo CC0. Nhạc cổ điển, dân ca và Giáng sinh là giai điệu đã thuộc phạm vi công cộng, bản thu được tạo mới. File bạn thêm chỉ nằm trong trình duyệt này, không tải lên mạng, nên hãy giữ file gốc.</p>
			<p>Nhạc trẻ và remix thuộc về nghệ sĩ và hãng đĩa. Trang này không lưu bản nhạc nào của họ, chỉ mở video bằng trình phát của YouTube, nên có thể có quảng cáo và cần có mạng. Trang chỉ kết nối tới YouTube khi bạn bấm nghe một bài như vậy.</p>
		</footer>
	</div>
</template>

<style scoped>
.hero { position: relative; display: grid; grid-template-columns: minmax(0, 1.05fr) minmax(0, 1fr); align-items: center; gap: 24px; padding: 28px var(--gut); background: linear-gradient(115deg, var(--mid), var(--deep)); color: #fff; }
.hero > :not(.scene) { position: relative; }
.rename { min-height: 44px; padding: 0 8px; border: 0; background: none; color: inherit; font: inherit; font-size: 14px; text-decoration: underline; cursor: pointer; }
form { display: flex; gap: 8px; max-width: 340px; }
form input { flex: 1; }
.day { display: grid; grid-template-columns: clamp(110px, 24cqw, 190px) minmax(0, 1fr); align-items: center; gap: 24px; margin: 28px var(--gut) 0; padding: 18px; border-radius: 14px; background: linear-gradient(115deg, var(--mid), var(--deep)); color: #fff; }
.day h2 { font: 500 15px/1.5 'Be Vietnam Pro', sans-serif; }
.day b { font: italic 700 clamp(24px, 3.6cqw, 34px)/1.2 'Playfair Display', Georgia, serif; }
.day p { margin: 2px 0 0; }
blockquote { margin: 12px 0 0; padding-left: 14px; border-left: 3px solid #fff; overflow-wrap: anywhere; }
.day .cta { margin-top: 16px; }
footer h2 { margin-top: 22px; }
h1 { margin: 4px 0 8px; font: italic 700 clamp(36px, 5.6cqw, 52px)/1.12 'Playfair Display', Georgia, serif; text-wrap: balance; }
.hero p { margin: 0; font-size: 17px; }
.hero .fan { max-width: 400px; justify-self: center; }
.cta { display: flex; flex-wrap: wrap; gap: 10px; margin-top: 22px; }
section, footer { padding: 28px var(--gut) 0; }
h2 { margin: 0; font: 700 26px/1.25 'Playfair Display', Georgia, serif; }
header { display: flex; align-items: center; gap: 4px; margin-bottom: 14px; }
header h2 { flex: 1; }
header a { padding: 10px; color: var(--soft); font-size: 14px; font-weight: 500; }
ul { display: grid; grid-auto-flow: column; grid-auto-columns: clamp(142px, 21cqw, 190px); gap: 18px; margin: 0 calc(var(--gut) * -1); padding: 0 var(--gut) 8px; list-style: none; overflow-x: auto; scroll-snap-type: x proximity; scroll-padding-inline: var(--gut); scrollbar-width: none; }
ul > * { scroll-snap-align: start; }
.moods > div { display: flex; flex-wrap: wrap; gap: 14px; margin-top: 14px; }
.moods .fan { max-width: 230px; margin-inline: auto; }
.moods a { flex: 1 1 210px; padding: 18px; border-radius: 14px; background: linear-gradient(150deg, var(--mid), var(--deep)); color: #fff; text-decoration: none; }
.moods b { display: block; margin-top: 6px; font: italic 700 21px/1.3 'Playfair Display', Georgia, serif; }
.moods a span:last-child { font-size: 14px; }
.moods a:hover :deep(.fan > :nth-child(2)) { transform: translateX(-46%) rotate(-13deg) scale(.88); }
.moods a:hover :deep(.fan > :nth-child(3)) { transform: translateX(46%) rotate(13deg) scale(.88); }
footer { padding-bottom: 32px; }
footer p { max-width: 68ch; margin: 8px 0 0; color: var(--soft); }
@container (max-width: 560px) {
	.hero { grid-template-columns: minmax(0, 1fr); padding-block: 20px; gap: 12px; }
	.hero .fan { order: -1; max-width: 290px; }
	.shelf .icon { display: none; }
	.day { grid-template-columns: 84px minmax(0, 1fr); gap: 14px; align-items: start; }
	.day .cta { margin-left: -98px; }
}
</style>
