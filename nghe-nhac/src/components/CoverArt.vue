<script setup>
// Bìa vuông. Bài có sẵn dùng ảnh SVG (tải khi cần); bài hoặc danh sách của người dùng thì vẽ bằng CSS.
defineProps({ cover: String, name: String, color: String, eager: Boolean })
</script>

<template>
	<img v-if="cover" class="cover" :src="cover" alt="" width="400" height="400" :loading="eager ? 'eager' : 'lazy'" decoding="async" draggable="false">
	<span v-else class="cover drawn tone" :style="{ '--c': color }" aria-hidden="true">{{ name?.trim()[0]?.toUpperCase() }}</span>
</template>

<style scoped>
.cover { display: block; width: 100%; height: auto; aspect-ratio: 1; border-radius: var(--round, 8px); background: var(--raise); }
.drawn { container-type: inline-size; display: grid; place-items: center; background: radial-gradient(circle at 78% 18%, var(--tint) 0 22%, transparent 22.5%), linear-gradient(160deg, var(--c), var(--deep)); color: #fff; line-height: 1; }
.drawn { font-family: 'Playfair Display', serif; font-style: italic; font-weight: 700; font-size: 20px; }
@supports (font-size: 1cqw) { .drawn::first-letter { font-size: 48cqw; } }
</style>
