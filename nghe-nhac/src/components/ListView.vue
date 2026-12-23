<script setup>
import { computed, nextTick, ref } from 'vue'
import AppIcon from './AppIcon.vue'
import CoverArt from './CoverArt.vue'
import MoodScene from './MoodScene.vue'
import SongRow from './SongRow.vue'
import { useLibrary } from '../composables/useLibrary.js'
import { usePlayer } from '../composables/usePlayer.js'

const props = defineProps({ list: Object, empty: String })
defineEmits(['menu', 'add'])
const { all, liked, toggleLike, renamePlaylist, deletePlaylist, dropFromPlaylist, remove } = useLibrary()
const { current, playing, play, toggle, forget } = usePlayer()

const first = computed(() => props.list.songs[0])
const minutes = computed(() => Math.round(props.list.songs.reduce((n, s) => n + (s.duration ?? 0), 0) / 60))
const length = computed(() => props.list.songs.some(s => s.yt) ? '' : `, khoảng ${minutes.value} phút`)
const here = computed(() => playing.value && props.list.songs.some(s => s.id === current.value.id))
const naming = ref(false)
const name = ref('')
const field = ref(null)

// Phát từ kết quả tìm kiếm thì nghe tiếp cả thư viện, không quẩn trong vài kết quả
const press = song => song.id === current.value.id ? toggle() : play(song, props.list.id === 'search' ? all.value : props.list.songs)

async function startNaming() {
	name.value = props.list.name
	naming.value = true
	await nextTick()
	field.value.select()
}

function saveName() {
	if (!name.value.trim()) return
	renamePlaylist(props.list.id, name.value.trim())
	naming.value = false
}

// Trong danh sách phát thì chỉ bỏ bài ra; trong "Nhạc tôi thêm" thì xoá hẳn file khỏi trình duyệt
const dropText = computed(() => props.list.editable ? 'Bỏ khỏi danh sách' : props.list.id === 'own' ? 'Xoá bài' : undefined)
function dropSong(song) {
	if (props.list.editable) return dropFromPlaylist(props.list.id, song)
	forget(song.id)
	remove(song)
}

function drop() {
	deletePlaylist(props.list.id)
	location.hash = 'home'
}
</script>

<template>
	<div>
		<header class="tone" :style="{ '--c': first?.color ?? '#7a62c9' }">
			<MoodScene v-if="list.scene" :kind="list.scene" />
			<CoverArt :key="first?.id" :cover="first?.cover" :name="list.name" :color="first?.color ?? '#7a62c9'" eager />
			<div>
				<form v-if="naming" @submit.prevent="saveName" @keydown.esc="naming = false">
					<input id="list-name" ref="field" v-model="name" aria-label="Tên danh sách" maxlength="60" required>
					<button class="solid">Lưu</button>
				</form>
				<h1 v-else>{{ list.name }}</h1>
				<p>{{ list.note }}</p>
				<p v-if="first">{{ list.songs.length }} bài{{ length }}</p>
				<div class="cta">
					<button v-if="first" type="button" class="solid" @click="here ? toggle() : play(first, list.songs)"><AppIcon :name="here ? 'pause' : 'play'" />{{ here ? 'Tạm dừng' : 'Phát tất cả' }}</button>
					<template v-if="list.editable">
						<button type="button" class="ghost" @click="startNaming"><AppIcon name="edit" />Đổi tên</button>
						<button type="button" class="ghost" @click="drop"><AppIcon name="trash" />Xoá danh sách</button>
					</template>
					<button v-if="list.id === 'own'" type="button" class="ghost" @click="$emit('add')"><AppIcon name="plus" />Thêm nhạc</button>
				</div>
			</div>
		</header>
		<TransitionGroup id="list" tag="ul" name="row">
			<SongRow v-for="s in list.songs" :key="s.id" :song="s" :active="s.id === current.id" :playing="playing" :liked="liked.has(s.id)" :drop="dropText"
				@play="press(s)" @like="toggleLike(s.id)" @menu="$emit('menu', s)" @drop="dropSong(s)" />
		</TransitionGroup>
		<p v-if="!first" class="empty">{{ empty }}</p>
	</div>
</template>

<style scoped>
header { position: relative; display: grid; grid-template-columns: clamp(110px, 24cqw, 200px) minmax(0, 1fr); align-items: end; gap: 24px; padding: 28px var(--gut); background: linear-gradient(115deg, var(--mid), var(--deep)); color: #fff; --round: 10px; }
header > :not(.scene) { position: relative; }
h1 { margin: 0 0 6px; font: italic 700 clamp(30px, 5.4cqw, 50px)/1.15 'Playfair Display', Georgia, serif; overflow-wrap: anywhere; }
p { margin: 0; }
.cta { display: flex; flex-wrap: wrap; align-items: center; gap: 8px; margin-top: 16px; }
.cta .ghost { padding-left: 16px; }
form { display: flex; flex-wrap: wrap; gap: 8px; margin-bottom: 8px; }
form input { flex: 1 1 160px; }
ul { list-style: none; margin: 0; padding: 14px calc(var(--gut) - 8px); }
.empty { padding: 20px var(--gut) 40px; color: var(--soft); }
.row-move, .row-enter-active, .row-leave-active { transition: transform .3s, opacity .3s; }
.row-enter-from, .row-leave-to { opacity: 0; transform: translateX(-12px); }
.row-leave-active { position: absolute; }
@container (max-width: 480px) { header { gap: 16px; padding-block: 20px; } .cta { gap: 6px; } .cta > button { min-height: 44px; gap: 6px; padding: 0 12px 0 10px; font-size: 14px; white-space: nowrap; } }
</style>
