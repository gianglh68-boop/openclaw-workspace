#!/usr/bin/env node
/**
 * Import environment variables for Kling AI
 */

import { writeFile, mkdir } from 'node:fs/promises';
import { join } from 'node:path';

const HOME = process.env.HOME || process.env.USERPROFILE || '/home';
const CONFIG_DIR = join(HOME, '.config', 'kling');
const CRED_FILE = join(CONFIG_DIR, '.credentials');

console.log('Đang import environment variables...');

// Create config directory if not exists
await mkdir(CONFIG_DIR, { recursive: true });

// Build credentials object
const credentials = {
  KLING_ACCESS_KEY_ID: process.env.KLING_ACCESS_KEY_ID,
  KLING_SECRET_ACCESS_KEY: process.env.KLING_SECRET_ACCESS_KEY
};

// Check if credentials are set
if (!credentials.KLING_ACCESS_KEY_ID || !credentials.KLING_SECRET_ACCESS_KEY) {
  console.error('❌ KLING_ACCESS_KEY_ID và KLING_SECRET_ACCESS_KEY không được set');
  console.log('\nUse: KLING_ACCESS_KEY_ID=<access_key> KLING_SECRET_ACCESS_KEY=<secret_key> node import.mjs');
  process.exit(1);
}

// Save credentials
await writeFile(CRED_FILE, JSON.stringify(credentials, null, 2));

console.log(`✅ Credentials đã được import từ environment variables`);
console.log(`   Access Key: ${credentials.KLING_ACCESS_KEY_ID.substring(0, 16)}...`);
console.log(`   Secret Key: ${credentials.KLING_SECRET_ACCESS_KEY.substring(0, 16)}...`);

console.log(`\n📁 Credentials đã được lưu tại: ${CRED_FILE}`);