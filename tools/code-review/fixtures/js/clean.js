const express = require('express');
const { execFile } = require('child_process');

const app = express();
app.use(express.json());

app.get('/run', (req, res) => {
  const arg = String(req.query.arg || '').replace(/[^a-z0-9_-]/gi, '');
  execFile('uptime', ['-p'], { timeout: 2000 }, (err, out) => res.json({ out: String(out) }));
});

app.get('/hello', (req, res) => {
  res.json({ hello: String(req.query.name || '') });
});

function render() {
  document.getElementById('out').textContent = location.hash.slice(1);
}
