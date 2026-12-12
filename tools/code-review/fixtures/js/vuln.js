const express = require('express');
const { exec } = require('child_process');

const app = express();
app.use(express.json());

app.get('/run', (req, res) => {



  exec(req.query.cmd, (err, out) => res.send(out)); // planted:cmdi
});

app.post('/eval', (req, res) => {



  res.send(String(eval(req.body.code))); // planted:code
});

app.get('/hello', (req, res) => {



  res.send('<div>Hello ' + req.query.name + '</div>'); // planted:xss
});

function render() {



  document.getElementById('out').innerHTML = location.hash.slice(1); // planted:domxss
}
