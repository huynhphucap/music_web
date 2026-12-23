<script setup>
import { onMounted, ref } from 'vue'
import AppIcon from './AppIcon.vue'
import { usePlayer } from '../composables/usePlayer.js'

// Khung này luôn có trong trang (chỉ ẩn khi không dùng): dời iframe đi chỗ khác thì video sẽ tải lại từ đầu.
defineProps({ big: Boolean })
defineEmits(['size'])
const { video, trouble, videoBox } = usePlayer()
const box = ref(null)
onMounted(() => { videoBox.value = box.value })
</script>

<template>
	<section v-show="video" class="dock" :class="{ big }" aria-label="Video YouTube">
		<div ref="box" class="screen" />
		<p v-if="trouble" role="status">{{ trouble }}</p>
		<footer v-if="video">
			<a :href="`https://www.youtube.com/watch?v=${video.yt}`" target="_blank" rel="noopener">Mở trên YouTube</a>
			<button type="button" class="chip" @click="$emit('size')"><AppIcon :name="big ? 'down' : 'grow'" />{{ big ? 'Thu nhỏ' : 'Phóng to' }}</button>
		</footer>
	</section>
</template>

<style scoped>
.dock { display: flex; flex-direction: column; border-radius: 14px; background: #000; overflow: hidden; }
.screen { height: 206px; }
.screen :deep(iframe) { display: block; width: 100%; height: 100%; border: 0; }
p { margin: 0; padding: 10px 14px; background: var(--raise); font-size: 14px; }
footer { display: flex; align-items: center; justify-content: space-between; gap: 8px; padding: 4px 6px 4px 14px; background: var(--panel); }
a { padding: 10px 0; color: var(--soft); font-size: 14px; }
.chip { background: none; font-size: 14px; padding-inline: 8px 10px; }
.big .screen { flex: 1; min-height: 206px; }
@media (max-width: 860px) { .dock { border-radius: 0; } }
</style>
