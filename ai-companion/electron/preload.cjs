// 预加载：在隔离上下文中向渲染进程暴露最小 API
const { contextBridge } = require('electron')

contextBridge.exposeInMainWorld('companion', {
  platform: process.platform,
  versions: { electron: process.versions.electron, chrome: process.versions.chrome },
})
