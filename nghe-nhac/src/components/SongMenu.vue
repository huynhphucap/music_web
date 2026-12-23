<script setup>
import { nextTick, ref } from 'vue'
import AppIcon from './AppIcon.vue'
import CoverArt from './CoverArt.vue'
import { useLibrary } from '../composables/useLibrary.js'
import { usePlayer } from '../composables/usePlayer.js'

const { notes, writeNote, playlists, createPlaylist, toggleInPlaylist, edit, remove } = useLibrary()
const { forget } = usePlayer()
const box = ref(null)
const song = ref(null)
const title = ref('')
const artist = ref('')
const fresh = ref('')
const note = ref('')

async function open(s) {
	song.value = s
	title.value = s.title
	artist.value = s.artist
	fresh.value = ''
	note.value = notes[s.id] ?? ''
	await nextTick()
	box.value.showModal()
}

function create() {
	createPlaylist(fresh.value.trim(), [song.value.id])
	fresh.value = ''
}

function save() {
	if (!title.value.trim()) return
	edit(song.value, title.value.trim(), artist.value.trim() || 'Chưa rõ nghệ sĩ')
	box.value.close()
}

function drop() {
	box.value.close()
	forget(song.value.id)
	remove(song.value)
}

defineExpose({ open })
</script>

<template>
	<dialog ref="box" aria-labelledby="menu-title" @click.self="box.close()">
		<div v-if="song">
			<header>
				<CoverArt :cover="song.cover" :name="song.title" :color="song.color" />
				<h2 id="menu-title">{{ song.title }}</h2>
				<button type="button" class="chip" @click="box.close()">Xong</button>
			</header>
			<h3><label for="song-note">Vì sao bạn thích bài này?</label></h3>
			<textarea id="song-note" v-model="note" rows="2" maxlength="200" placeholder="Một câu cho riêng mình" @input="writeNote(song.id, note.trim())" />
			<h3>Thêm vào danh sách phát</h3>
			<label v-for="p in playlists" :key="p.id" class="pick"><input :id="'in-' + p.id" type="checkbox" :checked="p.songs.includes(song.id)" @change="toggleInPlaylist(p.id, song.id)"><i><AppIcon name="check" /></i>{{ p.name }}</label>
			<form @submit.prevent="create"><input id="new-list" v-model="fresh" placeholder="Tên danh sách mới" aria-label="Tên danh sách mới" maxlength="60" required><button class="solid">Tạo</button></form>
			<template v-if="song.own">
				<h3>Sửa thông tin</h3>
				<form @submit.prevent="save">
					<input id="edit-title" v-model="title" aria-label="Tên bài" maxlength="120" required>
					<input id="edit-artist" v-model="artist" aria-label="Nghệ sĩ" maxlength="120">
					<button class="solid">Lưu</button>
					<button type="button" class="ghost" @click="drop"><AppIcon name="trash" />Xoá bài</button>
				</form>
			</template>
			<p v-else>{{ song.license }}</p>
		</div>
	</dialog>
</template>

<style scoped>
dialog { width: min(420px, calc(100vw - 32px)); max-height: 84vh; padding: 0; border: 0; border-radius: 16px; background: var(--raise); color: var(--ink); box-shadow: 0 24px 70px #000a; }
dialog[open] { animation: pop .25s ease-out; }
@keyframes pop { from { opacity: 0; transform: translateY(18px) scale(.97); } }
dialog::backdrop { background: #0009; }
dialog > div { padding: 18px; }
header { display: grid; grid-template-columns: 52px minmax(0, 1fr) auto; align-items: center; gap: 12px; }
h2 { margin: 0; font: italic 700 21px/1.25 'Playfair Display', Georgia, serif; }
h3 { margin: 18px 0 8px; font-size: 14px; font-weight: 500; color: var(--soft); }
.pick { display: flex; align-items: center; gap: 12px; min-height: 44px; cursor: pointer; }
.pick input { position: absolute; opacity: 0; }
i { display: grid; place-items: center; width: 24px; height: 24px; border: 2px solid var(--soft); border-radius: 7px; color: transparent; }
i svg { width: 18px; }
input:checked + i { background: var(--tint); border-color: var(--tint); color: var(--night); }
input:focus-visible + i { outline: 3px solid var(--tint); outline-offset: 2px; }
form { display: flex; flex-wrap: wrap; gap: 8px; }
form input { flex: 1 1 180px; }
textarea { display: block; width: 100%; padding: 10px 14px; border: 2px solid #4b4252; border-radius: 14px; background: var(--night); color: var(--ink); font: 16px/1.5 'Be Vietnam Pro', sans-serif; resize: vertical; }
textarea::placeholder { color: var(--soft); }
p { margin: 16px 0 0; font-size: 14px; color: var(--soft); }
</style>
