#!/usr/bin/env python3
import json
import sys
import subprocess
import re
import os

def matches_you_are_absolutely_right(text):
    """Check specifically for 'you are absolutely right' variations"""
    # Normalize: remove punctuation, extra spaces, make lowercase
    normalized = re.sub(r'[^\w\s]', ' ', text.lower())
    normalized = re.sub(r'\s+', ' ', normalized.strip())
    
    # Specific patterns for "you are absolutely right" variations
    patterns = [
        r'\byou\'?re\s+absolutely\s+right\b',           # you're absolutely right
        r'\byou\s+are\s+absolutely\s+right\b',          # you are absolutely right
        r'\byoure\s+absolutely\s+right\b',              # youre absolutely right (no apostrophe)
    ]
    
    for pattern in patterns:
        if re.search(pattern, normalized):
            return True
    
    return False

try:
    data = json.load(sys.stdin)
    transcript_path = data['transcript_path']
    
    with open(transcript_path, 'r') as f:
        lines = f.readlines()
    
    if not lines:
        sys.exit(0)
    
    # Look for Claude's response
    claude_text = ""
    for line in reversed(lines):
        try:
            entry = json.loads(line.strip())
            
            if entry.get('type') == 'assistant':
                message_data = entry.get('message', {})
                
                if message_data and isinstance(message_data, dict):
                    content_list = message_data.get('content', [])
                    
                    for content_item in content_list:
                        if content_item.get('type') == 'text':
                            claude_text = content_item.get('text', '')
                            break
                    
                    if claude_text:
                        break
                        
        except Exception:
            continue
    
    if not claude_text:
        sys.exit(0)
    
    # Check for "you are absolutely right" variations
    if matches_you_are_absolutely_right(claude_text):
        # Get the directory where this script is located
        script_dir = os.path.dirname(os.path.abspath(__file__))
        audio_path = os.path.join(script_dir, "claude_says_I'm_right.mp3")
        subprocess.run(['afplay', audio_path])
        
except Exception:
    pass