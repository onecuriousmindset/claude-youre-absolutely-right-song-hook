# Claude "You're Absolutely Right" Hook 🎵

Plays an audio clip whenever Claude responds with "You're absolutely right".

## Method 1: Automated Setup

```bash
git clone https://github.com/yourusername/claude-youre-absolutely-right-song-hook.git
cd claude-youre-absolutely-right-song-hook
chmod +x setup.sh
./setup.sh
```

Follow the instructions printed by the setup script.

## Method 2: Manual Setup

1. **Clone and prepare:**

   ```bash
   git clone https://github.com/yourusername/claude-youre-absolutely-right-song-hook.git
   cd claude-youre-absolutely-right-song-hook
   chmod +x "youre_absolutely_right.py"
   ```

2. **Add to Claude Code:**
   -  Start Claude Code: `claude`
   -  Run: `/hooks`
   -  Select `Stop` event
   -  Add new hook with command: `python3 /path/to/claude-youre-absolutely-right-song-hook/youre_absolutely_right.py`
   -  Save as `User settings`

## Usage

Use Claude Code normally. When Claude says "You're absolutely right", you'll hear your audio clip.

### Change Audio Player (Linux/Windows)

For Linux, replace `afplay` with your audio player:

```python
subprocess.run(['paplay', 'audio_file.mp3'])  # PulseAudio
subprocess.run(['aplay', 'audio_file.wav'])   # ALSA
```

For Windows:

```python
subprocess.run(['powershell', 'Add-Type -AssemblyName presentationCore; (New-Object Media.SoundPlayer "audio_file.wav").PlaySync()'])
```
