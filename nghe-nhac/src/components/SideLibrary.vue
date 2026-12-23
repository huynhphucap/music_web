<script setup>
import { computed } from 'vue'
import AppIcon from './AppIcon.vue'
import CoverArt from './CoverArt.vue'
import { moods } from '../songs.js'
import { useLibrary } from '../composables/useLibrary.js'

const props = defineProps({ view: String })
defineEmits(['create'])
const { playlists, collection, deletePlaylist } = useLibrary()

const groups = computed(() => [
	{ name: 'Của bạn', lists: ['liked', 'own', ...playlists.value.map(p => p.id)].map(collection) },
	{ name: 'Tuyển tập', lists: ['songs', ...moods.map(m => m.id)].map(collection) },
])
function drop(id) {
	deletePlaylist(id)
	if (props.view === id) location.hash = 'home'
}
const TONES = { liked: '#e8354a', own: '#2f7f9e' }
</script>

<template>
	<nav aria-label="Thư viện">
		<header>
			<h2>Thư viện</h2>
			<button type="button" class="chip" @click="$emit('create')"><AppIcon name="plus" />Tạo danh sách</button>
		</header>
		<template v-for="g in groups" :key="g.name">
			<h3>{{ g.name }}</h3>
			<div v-for="l in g.lists" :key="l.id" class="row">
				<a :href="'#' + l.id" :aria-current="view === l.id ? 'page' : undefined">
					<CoverArt :cover="TONES[l.id] ? undefined : l.songs[0]?.cover" :name="l.name" :color="TONES[l.id] ?? '#7a62c9'" />
					<span><b>{{ l.name }}</b><small>{{ l.songs.length }} bài</small></span>
				</a>
				<button v-if="l.editable" type="button" class="icon" :aria-label="`Xoá danh sách ${l.name}`" title="Xoá danh sách" @click="drop(l.id)"><AppIcon name="trash" /></button>
			</div>
		</template>
	</nav>
</template>

<style scoped>
nav { padding: 16px 8px; }
header { display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 6px; padding: 0 8px; }
h2 { margin: 0; font: 700 22px/1.3 'Playfair Display', Georgia, serif; }
h3 { margin: 18px 8px 4px; font-size: 14px; font-weight: 500; color: var(--soft); }
.row { display: flex; align-items: center; border-radius: 10px; }
.row:hover, .row:has([aria-current]) { background: var(--raise); }
a { flex: 1; display: grid; grid-template-columns: 46px minmax(0, 1fr); align-items: center; gap: 12px; padding: 7px 8px; border-radius: 10px; color: inherit; text-decoration: none; --round: 6px; }
a[aria-current] b { color: var(--tint); }
span { display: grid; }
b { font-weight: 500; overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
small { font-size: 13px; color: var(--soft); }
</style>
