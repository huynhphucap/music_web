import { defineConfig } from 'vite'
import vue from '@vitejs/plugin-vue'

// base tương đối: bản build đặt ở thư mục nào trên máy chủ cũng chạy được
export default defineConfig({ base: './', plugins: [vue()] })
