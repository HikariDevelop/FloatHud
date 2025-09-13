const { contextBridge, ipcRenderer } = require('electron');

contextBridge.exposeInMainWorld("electronAPI", {
  exitApp: () => ipcRenderer.send("app-exit"),
  setMouse: (ignore) => ipcRenderer.send("set-mouse", ignore)
});
