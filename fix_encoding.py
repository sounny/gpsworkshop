#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Fix encoding issues in quiz.html"""

import os

# Use dynamic path resolution
base_dir = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(base_dir, 'quiz.html')

# Read the file with explicit UTF-8 encoding
if not os.path.exists(file_path):
    print(f"File not found: {file_path}")
    exit(1)

with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
    content = f.read()

# Create a dictionary of replacements for double-encoded UTF-8 chars
replacements = {
    'ðŸ"¡': '📡',
    'ðŸŽ¯': '🎯',
    'ðŸ§ ': '🧠',
    'âœ…': '✅',
    'âŒ': '❌',
    'â†': '←',
    "â†'": '→',
    'â€¢': '•',
    'â¤ï¸': '❤️',
    'Â°': '°',
}

# Apply replacements
for old, new in replacements.items():
    content = content.replace(old, new)

# Write back with UTF-8 encoding
with open(file_path, 'w', encoding='utf-8') as f:
    f.write(content)

print('Done - encoding fixed!')
