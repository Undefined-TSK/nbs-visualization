import { defineConfig } from 'vite';
import react from '@vitejs/plugin-react';
// base './' 使构建产物可被 Electron 以 file:// 加载，也可直接浏览器打开验收
export default defineConfig({
    base: './',
    plugins: [react()],
    server: { port: 5173, strictPort: true },
    build: {
        outDir: 'dist',
        emptyOutDir: true,
    },
});
