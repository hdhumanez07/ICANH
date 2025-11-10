import { defineConfig } from 'vite';
import laravel from 'laravel-vite-plugin';
import tailwindcss from '@tailwindcss/vite';
import vue from '@vitejs/plugin-vue';

export default defineConfig({
    plugins: [
        laravel({
            input: ['resources/css/app.css', 'resources/js/app.js'],
            refresh: true,
        }),
        vue(),
        tailwindcss(),
    ],
    server: {
        host: '0.0.0.0',
        port: 5173,
        hmr: {
            host: 'localhost',
        },
        watch: {
            // Reducir polling interval o usar eventos si es posible
            usePolling: true,
            interval: 1000, // Polling cada 1 segundo en lugar de 100ms por defecto
            // Ignorar directorios innecesarios
            ignored: [
                '**/vendor/**',
                '**/node_modules/**',
                '**/storage/**',
                '**/public/build/**',
                '**/.git/**',
            ],
        },
        // Aumentar el timeout para evitar recargas prematuras
        middlewareMode: false,
    },
    // Optimización de dependencias
    optimizeDeps: {
        include: ['vue', 'axios', 'pinia'], // Pre-bundle estas dependencias
        exclude: [], // Excluir dependencias que no necesitan pre-bundling
    },
    // Cache de build para mejorar velocidad
    build: {
        rollupOptions: {
            output: {
                manualChunks: {
                    'vendor': ['vue', 'pinia'],
                    'axios': ['axios'],
                },
            },
        },
    },
});
