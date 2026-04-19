const { spawn } = require('child_process');
const fs = require('fs');
const path = require('path');

// Read credentials
const credPath = path.join(process.env.HOME, '.config/kling/.credentials');
const config = JSON.parse(fs.readFileSync(credPath, 'utf8'));

console.log('Đang kiểm tra account Kling AI...');

// Spawn kling account command
const kling = spawn('node', ['scripts/kling.mjs', 'account'], {
  cwd: '/Users/giangmy/.openclaw/workspace/skills/klingai',
  env: {
    ...process.env,
    KLING_ACCESS_KEY_ID: config.KLING_ACCESS_KEY_ID,
    KLING_SECRET_ACCESS_KEY: config.KLING_SECRET_ACCESS_KEY
  }
});

kling.stdout.on('data', (data) => {
  console.log(`stdout: ${data}`);
});

kling.stderr.on('data', (data) => {
  console.error(`stderr: ${data}`);
});

kling.on('close', (code) => {
  console.log(`Process exited with code ${code}`);
  
  // Check if account was successfully bound
  const identityPath = path.join(process.env.HOME, '.config/kling/identity.json');
  if (fs.existsSync(identityPath)) {
    console.log('✅ Account đã được bind thành công!');
    const identity = JSON.parse(fs.readFileSync(identityPath, 'utf8'));
    console.log(`User ID: ${identity.userId}`);
    console.log(`Email: ${identity.email}`);
  } else {
    console.log('❌ Account chưa được bind');
  }
});