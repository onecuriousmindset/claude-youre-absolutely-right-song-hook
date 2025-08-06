#!/bin/bash

# Claude "You're Absolutely Right" Hook Setup Script

echo "🎵 Setting up Claude 'You're Absolutely Right' Hook..."

# Get the current directory (where the script is located)
SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" &> /dev/null && pwd )"

# Make the Python script executable
echo "📝 Making script executable..."
chmod +x "$SCRIPT_DIR/you're_absolutely_right.py"

# Test if afplay is available (macOS check)
if ! command -v afplay &> /dev/null; then
    echo "⚠️  Warning: afplay not found. This script is designed for macOS."
    echo "   For other systems, you'll need to modify the audio player in the script."
fi

# Test the audio file
echo "🔊 Testing audio file..."
if [ -f "$SCRIPT_DIR/claude_says_I'm_right.mp3" ]; then
    afplay "$SCRIPT_DIR/claude_says_I'm_right.mp3" &
    echo "   If you heard audio, everything is working!"
else
    echo "⚠️  Audio file not found: claude_says_I'm_right.mp3"
    echo "   Make sure you've added the audio file to this directory."
fi

echo ""
echo "✅ Setup complete!"
echo ""
echo "Next steps:"
echo "1. Start Claude Code: claude"
echo "2. Run: /hooks"
echo "3. Select 'Stop' event"
echo "4. Add new hook with command: python3 $SCRIPT_DIR/you're_absolutely_right.py"
echo "5. Save as 'User settings'"
echo ""
echo "Happy coding! 🚀"