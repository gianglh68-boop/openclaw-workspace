#!/usr/bin/env node
/**
 * Default module for Kling AI
 */

import { readFile } from 'node:fs/promises';
import { join } from 'node:path';

const HOME = process.env.HOME || process.env.USERPROFILE || '/home';
const IDENTITY_FILE = join(HOME, '.config', 'kling', 'identity.json');

export async function main() {
  const sub = process.argv[2];
  
  if (!sub || sub === '--help') {
    console.log(`Kling AI Account Management
    
Usage:
  node kling.mjs account [command]

Commands:
  auth              Start authentication process
  import            Import credentials from environment
  import-env        Import credentials from environment variables  
  bind-url          Print authorization URL for browser login
  profile           Show user profile
  quota             Show API quota information
  status            Check account status
  test              Test API connectivity
  help              Show this help message
  
Environment Variables:
  KLING_ACCESS_KEY_ID     Access key ID
  KLING_SECRET_ACCESS_KEY Secret access key
  KLING_BASE_URL         API base URL (default: https://kling.ai)
  KLING_TOKEN           Session token
  
Examples:
  node kling.mjs account import
  KLING_ACCESS_KEY_ID=<key> KLING_SECRET_ACCESS_KEY=<secret> node kling.mjs account import-env
  KLING_BASE_URL=https://kling.ai node kling.mjs account auth`);
    return;
  }
  
  switch (sub) {
    case 'auth':
    case 'account':
      await import('./auth.mjs').then(authModule => authModule.main());
      break;
      
    case 'import':
      await import('./import.mjs').then(importModule => importModule.default());
      break;
      
    case 'import-env':
      // Environment variables are already loaded into process.env
      await import('./import.mjs').then(importModule => importModule.default());
      break;
      
    case 'bind-url':
      const deviceCode = Math.random().toString(36).substring(2, 8).toUpperCase();
      const base = process.env.KLING_BASE_URL || 'https://kling.ai';
      const authUrl = `${base}/dev/claw-auth?userCode=${deviceCode}`;
      console.log(`Authorization URL: ${authUrl}`);
      console.log(`Please open this URL in your browser to complete authentication.`);
      break;
      
    case 'test':
    case 'profile':
    case 'quota':
      await import('./video.mjs').then(videoModule => videoModule.main());
      break;
      
    case 'status':
      try {
        const identity = await readFile(IDENTITY_FILE, 'utf-8');
        const data = JSON.parse(identity);
        console.log('═══ Account Status ═══');
        console.log(`User ID: ${data.userId || 'N/A'}`);
        console.log(`Email: ${data.email || 'N/A'}`);
        console.log(`Status: ${data.status || 'Active'}`);
        console.log(`════════════════════`);
      } catch (err) {
        console.log('❌ Account chưa được bind');
      }
      break;
      
    default:
      console.error(`Unknown command: ${sub}`);
      console.log(`Use "node kling.mjs account --help" for more information.`);
      process.exit(1);
  }
}