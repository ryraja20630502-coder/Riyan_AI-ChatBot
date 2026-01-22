const { app, BrowserWindow } = require('electron');
const { spawn } = require('child_process');

let pyProcess = null;

function createWindow () {
  const win = new BrowserWindow({
    width: 1200,
    height: 800,
    webPreferences: {
      nodeIntegration: true,
      contextIsolation: false
    }
  });

  win.loadFile('index.html');

  // Start Python Assistant
  pyProcess = spawn('python', ['riyan.py']);

  pyProcess.stdout.on('data', (data) => {
    console.log(`PYTHON: ${data}`);
  });

  pyProcess.stderr.on('data', (data) => {
    console.error(`ERROR: ${data}`);
  });
}

app.whenReady().then(createWindow);

app.on('window-all-closed', () => {
  if (pyProcess) pyProcess.kill();
  if (process.platform !== 'darwin') app.quit();
});
