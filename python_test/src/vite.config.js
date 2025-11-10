import { defineConfig } from 'vite';
import vue from '@vitejs/plugin-vue';
import { resolve } from 'path';

export default defineConfig({
  plugins: [vue()],
  root: __dirname,
  base: '/',
  build: {
    outDir: resolve(__dirname, 'static/dist'),
    manifest: true,
    rollupOptions: {
      input: resolve(__dirname, 'static/js/main.js'),
    },
  },
  server: {
    host: '0.0.0.0',
    port: 5173,
    watch: {
      usePolling: true,
      interval: 1000,
      ignored: ['**/staticfiles/**', '**/migrations/**', '**/__pycache__/**', '**/.*']
    },
    hmr: {
      host: 'localhost',
      port: 5173,
    },
  },
  optimizeDeps: {
    include: ['vue', 'axios', 'pinia']
  },
  resolve: {
    alias: {
      '@': resolve(__dirname, 'static/js')
    }
  }
});
