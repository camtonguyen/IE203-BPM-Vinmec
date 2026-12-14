import { fileURLToPath } from 'node:url'
import react from '@vitejs/plugin-react'
import type { ProxyOptions } from 'vite'
import { defineConfig } from 'vitest/config'

// App đọc thẳng data/event_log.csv và bpmn/to-be/C1-kham-ngoai-tru.bpmn ở thư mục gốc repo,
// không sao chép sang app/, nên dev server phải được phép đọc ra ngoài app/.
const repoRoot = fileURLToPath(new URL('..', import.meta.url))

// Camunda 8 chạy local bằng infra/docker-compose.yml. Trình duyệt gọi /camunda/v2/... cùng origin với app,
// Vite chuyển tiếp sang REST API nên không vướng CORS. Đổi địa chỉ bằng biến môi trường CAMUNDA_URL.
const camundaProxy: Record<string, ProxyOptions> = {
  '/camunda': {
    target: process.env.CAMUNDA_URL ?? 'http://localhost:8080',
    changeOrigin: true,
    rewrite: (path) => path.replace(/^\/camunda/, ''),
    configure: (proxy) => {
      // API local mở sẵn (CAMUNDA_SECURITY_AUTHENTICATION_UNPROTECTEDAPI=true trong infra/docker-compose.yml)
      // nên app không cần phiên đăng nhập. Cookie của localhost dùng chung cho mọi cổng: bỏ cookie để lời gọi
      // từ app luôn là request không có phiên, dù trình duyệt có đang đăng nhập Operate/Tasklist hay không.
      proxy.on('proxyReq', (proxyReq) => proxyReq.removeHeader('cookie'))
    },
  },
}

// https://vite.dev/config/
export default defineConfig({
  plugins: [react()],
  server: {
    fs: { allow: [repoRoot] },
    proxy: camundaProxy,
  },
  preview: { proxy: camundaProxy },
  test: {
    environment: 'node',
    include: ['src/**/*.test.ts'],
  },
})
