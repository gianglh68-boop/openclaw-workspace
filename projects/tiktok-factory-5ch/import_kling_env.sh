#!/bin/bash

echo "Import environment variables for Kling AI..."

# Read credentials from file
CRED_FILE="$HOME/.config/kling/.credentials"

if [ ! -f "$CRED_FILE" ]; then
    echo "❌ Credentials file not found: $CRED_FILE"
    exit 1
fi

# Extract credentials
KLING_ACCESS_KEY_ID=$(jq -r '.KLING_ACCESS_KEY_ID' "$CRED_FILE")
KLING_SECRET_ACCESS_KEY=$(jq -r '.KLING_SECRET_ACCESS_KEY' "$CRED_FILE")

if [ -z "$KLING_ACCESS_KEY_ID" ] || [ -z "$KLING_SECRET_ACCESS_KEY" ]; then
    echo "❌ Invalid credentials in file"
    exit 1
fi

# Export environment variables
export KLING_ACCESS_KEY_ID
export KLING_SECRET_ACCESS_KEY

echo "✅ Environment variables đã được import:"
echo "   KLING_ACCESS_KEY_ID: ${KLING_ACCESS_KEY_ID:0:16}..."
echo "   KLING_SECRET_ACCESS_KEY: ${KLING_SECRET_ACCESS_KEY:0:16}..."

echo ""
echo "Đang bind account với environment variables..."
cd /Users/giangmy/.openclaw/workspace/skills/klingai
node scripts/kling.mjs account import

echo ""
echo "Kiểm tra status..."
node scripts/kling.mjs account status