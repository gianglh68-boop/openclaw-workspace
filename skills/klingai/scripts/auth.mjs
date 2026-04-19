/**
 * Kling AI Authentication module
 * Handles account binding and token management
 */

import { writeFile, mkdir } from 'node:fs/promises';
import { join } from 'node:path';
import { randomBytes } from 'node:crypto';
import https from 'node:https';
import { parse } from 'node:url';

const KINGS_BASE = process.env.KLING_BASE_URL || 'https://kling.ai';
const IDENTITY_FILE = join(process.env.HOME, '.config/kling/identity.json');
const CRED_FILE = join(process.env.HOME, '.config/kling/.credentials');

async function createDeviceCode() {
  return randomBytes(16).toString('hex').substring(0, 4).toUpperCase();
}

function parseUrl(url) {
  try {
    return new URL(url);
  } catch {
    return null;
  }
}

function httpsGet(url, options = {}) {
  return new Promise((resolve, reject) => {
    const parsed = parseUrl(url);
    https.get(url, options, (res) => {
      let data = '';
      res.on('data', chunk => data += chunk);
      res.on('end', () => resolve({ status: res.statusCode, body: data }));
    }).on('error', reject);
  });
}

async function tryBindDevice() {
  console.log('━━━ Bind Device ━━━');
  console.log(`Using bind base / 当前 bind 基址:`);
  console.log(`  ${KINGS_BASE}`);
  
  const deviceCode = createDeviceCode();
  
  // Get session ID from server
  const initUrl = `${KINGS_BASE}/dev/claw-init`;
  console.log(`Calling init-sessions / 调用 init-sessions …`);
  
  const initRes = await httpsGet(initUrl);
  const sessionData = JSON.parse(initRes.body);
  const sessionId = sessionData.sessionId;
  
  // Generate auth URL
  const authUrl = `${KINGS_BASE}/dev/claw-auth?sessionId=${sessionId}&userCode=${deviceCode}`;
  
  console.log(`\nOpen in browser / 请在浏览器完成授权:`);
  console.log(`  ${authUrl}\n`);
  
  // Poll for exchange token
  let retry = 0;
  const maxRetries = 120; // 2 minutes
  
  while (retry < maxRetries) {
    await new Promise(resolve => setTimeout(resolve, 1000));
    retry++;
    
    const pollUrl = `${KINGS_BASE}/dev/claw-exchange?sessionId=${sessionId}`;
    const pollRes = await httpsGet(pollUrl);
    const pollData = JSON.parse(pollRes.body);
    
    if (pollData.token) {
      console.log(`\n✅ Authentication successful!`);
      await saveIdentity(pollData);
      return pollData;
    }
    
    if (retry % 10 === 0) {
      console.log(`Polling exchange / 轮询 exchange …`);
    }
  }
  
  throw new Error('Authentication timeout');
}

async function saveIdentity(data) {
  try {
    const HOME = process.env.HOME || process.env.USERPROFILE || '/home';
    await mkdir(HOME + '/.config/kling', { recursive: true });
    await writeFile(IDENTITY_FILE, JSON.stringify(data));
    console.log(`✅ Credentials saved to: ${IDENTITY_FILE}`);
  } catch (err) {
    console.error(`❌ Error saving credentials: ${err.message}`);
  }
}

async function loadCredentials() {
  try {
    const fs = await import('node:fs');
    const HOME = process.env.HOME || process.env.USERPROFILE || '/home';
    const CRED_FILE = join(HOME, '.config/kling/.credentials');
    return JSON.parse(fs.readFileSync(CRED_FILE, 'utf-8'));
  } catch (err) {
    if (err.code === 'ENOENT') {
      throw new Error('No credentials file found');
    }
    throw err;
  }
}

async function tryLoadCredentials() {
  try {
    const creds = await loadCredentials();
    console.log(`\n━━━ Load Credentials ━━━`);
    console.log(`Access Key: ${creds.KLING_ACCESS_KEY_ID.substring(0, 16)}...`);
    console.log(`Secret Key: ${creds.KLING_SECRET_ACCESS_KEY.substring(0, 16)}...`);
    
    // Test credentials
    const testRes = await httpsGet(`${KINGS_BASE}/api/user/profile`, {
      headers: {
        'Authorization': `Bearer ${creds.KLING_ACCESS_KEY_ID}:${creds.KLING_SECRET_ACCESS_KEY}`
      }
    });
    
    if (testRes.status === 200) {
      console.log(`✅ Credentials valid!`);
      const identity = JSON.parse(testRes.body);
      await saveIdentity(identity);
      return;
    } else {
      throw new Error(`Invalid credentials: ${testRes.status}`);
    }
  } catch (err) {
    console.log(`\n❌ Credentials error: ${err.message}`);
  }
  
  throw new Error('No valid credentials');
}

async function main() {
  try {
    await tryLoadCredentials();
  } catch (err) {
    console.log(`\n${err.message}`);
    console.log(`No credentials / 无可用凭证，启动设备绑定 bind ━━━`);
    await tryBindDevice();
  }
}

export { main };