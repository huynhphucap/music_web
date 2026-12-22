<template><span class="eq" role="img" aria-label="Đang phát"><i /><i /><i /><i /></span></template>

<style scoped>
.eq { display: inline-flex; align-items: end; gap: 2px; width: 18px; height: 16px; }
i { flex: 1; height: 100%; border-radius: 1px; background: currentColor; transform-origin: bottom; animation: eq 1s ease-in-out infinite alternate; }
i:nth-child(2) { animation-duration: .7s; } i:nth-child(3) { animation-duration: 1.2s; } i:nth-child(4) { animation-duration: .85s; }
@keyframes eq { from { transform: scaleY(.25); } to { transform: scaleY(1); } }
@media (prefers-reduced-motion: reduce) { i { animation: none; transform: scaleY(.6); } }
</style>
