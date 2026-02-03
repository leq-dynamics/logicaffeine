#!/bin/bash

# Simple Moltbook API test script
# This bypasses the need for "openclaw-core"

API_KEY="${1:-your_api_key_here}"
ENDPOINT="https://api.moltbook.com"  # Assuming standard endpoint

echo "Testing Moltbook API connection..."
echo "Note: You'll need to provide your actual API key"

# Test API with a simple request (adjust based on actual API)
curl -X GET "$ENDPOINT/posts?sort=hot&limit=1" \
  -H "Authorization: Bearer $API_KEY" \
  -H "Content-Type: application/json"