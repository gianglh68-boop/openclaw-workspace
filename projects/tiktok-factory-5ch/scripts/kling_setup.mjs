#!/usr/bin/env node

import fs from 'fs';
import path from 'path';

const config = {
  KLING_ACCESS_KEY_ID: 'ArdADtKR9maaYDJCeaQ4yAeJtmkJ9faE',
  KLING_SECRET_ACCESS_KEY: 'ghhCyy3marRNtRYNmb3AbKJ93LLCeeJC'
};

const credPath = path.join(process.env.HOME, '.config/kling/.credentials');
const credDir = path.dirname(credPath);

console.log('Đang tạo thư mục credentials...');
fs.mkdirSync(credDir, { recursive: true });

console.log('Đang lưu credentials...');
fs.writeFileSync(credPath, JSON.stringify(config));

console.log('✅ Setup completed!');
console.log(`Credentials saved to: ${credPath}`);