<script setup>
import { onMounted, ref } from 'vue'
import AppIcon from './AppIcon.vue'
import { usePlayer } from '../composables/usePlayer.js'

// Khung này luôn có trong trang (chỉ ẩn khi không dùng): dời iframe đi chỗ khác thì video sẽ tải lại từ đầu.
defineProps({ big: Boolean })
defineEmits(['size', 'close'])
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
			<button type="button" class="icon" :aria-label="big ? 'Thu nhỏ video' : 'Phóng to video'" :title="big ? 'Thu nhỏ' : 'Phóng to'" @click="$emit('size')"><AppIcon :name="big ? 'down' : 'grow'" /></button>
			<button type="button" class="chip" aria-label="Tắt video" @click="$emit('close')"><AppIcon name="close" />Tắt</button>
		</footer>
	</section>
</template>

<style scoped>
.dock { display: flex; flex-direction: column; border-radius: 14px; background: #000; overflow: hidden; }
.screen { height: 206px; }
.screen :deep(iframe) { display: block; width: 100%; height: 100%; border: 0; }
p { margin: 0; padding: 10px 14px; background: var(--raise); font-size: 14px; }
footer { display: flex; align-items: center; gap: 4px; padding: 4px 6px 4px 14px; background: var(--panel); }
a { flex: 1; padding: 10px 0; line-height: 1.3; color: var(--soft); font-size: 14px; }
.chip { gap: 4px; font-size: 14px; padding-inline: 8px 12px; }
.big .screen { flex: 1; min-height: 206px; }
@media (max-width: 860px) { .dock { border-radius: 0; } }
</style>
