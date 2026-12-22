<script setup>
import { nextTick, ref } from 'vue'
import AppIcon from './AppIcon.vue'
import { clock } from '../format.js'

const props = defineProps({ song: Object, active: Boolean, playing: Boolean, liked: Boolean })
const emit = defineEmits(['play', 'like', 'remove', 'edit'])

const editing = ref(false)
const title = ref('')
const artist = ref('')
const first = ref(null)

async function start() {
	title.value = props.song.title
	artist.value = props.song.artist
	editing.value = true
	await nextTick()
	first.value.focus()
}

function save() {
	if (!title.value.trim()) return
	emit('edit', title.value.trim(), artist.value.trim() || 'Chưa rõ nghệ sĩ')
	editing.value = false
}
</script>

<template>
	<li :class="{ active }">
		<form v-if="editing" @submit.prevent="save" @keydown.esc="editing = false">
			<label>Tên bài <input :id="`t-${song.id}`" ref="first" v-model="title" required maxlength="120"></label>
			<label>Nghệ sĩ <input :id="`a-${song.id}`" v-model="artist" maxlength="120"></label>
			<button class="solid">Lưu</button>
			<button type="button" class="ghost" @click="editing = false">Huỷ</button>
		</form>
		<template v-else>
			<button class="main" type="button" :aria-current="active || undefined" @click="emit('play')">
				<span class="mini" :style="{ '--c': song.color }">
					<AppIcon :name="active && playing ? 'pause' : 'play'" />
				</span>
				<span class="names">
					<b>{{ song.title }}</b>
					<span>{{ song.artist }}</span>
				</span>
				<span class="license">{{ song.license }}</span>
				<span class="time">{{ clock(song.duration ?? NaN) }}</span>
			</button>
			<div class="acts">
				<template v-if="song.own">
					<button type="button" class="icon" :aria-label="`Sửa tên ${song.title}`" @click="start"><AppIcon name="edit" /></button>
					<button type="button" class="icon" :aria-label="`Xoá ${song.title}`" @click="emit('remove')"><AppIcon name="trash" /></button>
				</template>
				<button type="button" class="icon heart" :class="{ on: liked }" :aria-pressed="liked" :aria-label="`Yêu thích ${song.title}`" @click="emit('like')"><AppIcon name="heart" /></button>
			</div>
		</template>
	</li>
</template>

<style scoped>
li { display: flex; align-items: center; border-bottom: 1px solid var(--rule); }
.main { flex: 1; display: grid; grid-template-columns: 52px minmax(0, 1.3fr) minmax(0, 1fr) 48px; align-items: center; gap: 16px; padding: 12px 8px 12px 0; border: 0; background: none; color: inherit; font: inherit; text-align: start; cursor: pointer; }
.mini { width: 52px; height: 52px; border-radius: 50%; display: grid; place-items: center; color: #fff; background: radial-gradient(circle, var(--c) 52%, #1b0d20 54%); box-shadow: 0 0 0 1px #ffffff26; }
.mini svg { width: 20px; }
.names { display: grid; }
b { font: 600 20px/1.25 Phudu, 'Be Vietnam Pro', sans-serif; overflow-wrap: anywhere; }
.names span, .license, .time { font-size: 14px; color: var(--soft); }
.time { text-align: end; font-variant-numeric: tabular-nums; }
.active b { color: var(--hot); }
.main:hover b { text-decoration: underline; text-decoration-thickness: 2px; text-underline-offset: 4px; }
.acts { display: flex; }
.heart { opacity: .45; }
.heart.on { opacity: 1; color: var(--hot); }
form { flex: 1; display: flex; flex-wrap: wrap; align-items: end; gap: 12px; padding: 14px 0; }
label { flex: 1 1 200px; font-size: 14px; }
input { display: block; width: 100%; margin-top: 4px; }
@media (max-width: 760px) {
	.main { grid-template-columns: 48px minmax(0, 1fr) 42px; gap: 12px; }
	.mini { width: 48px; height: 48px; }
	.license { grid-column: 2 / -1; grid-row: 2; margin-top: -12px; font-size: 13px; }
	li { flex-wrap: nowrap; }
	.acts { flex-direction: column-reverse; }
}
</style>
