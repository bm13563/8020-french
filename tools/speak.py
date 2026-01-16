import subprocess
from pathlib import Path
from typing import Optional

AUDIO_DIR = Path(__file__).parent.parent / "audio"
AUDIO_DIR.mkdir(exist_ok=True)

_last_audio_path: Optional[Path] = None


def play_audio(audio_path: Path) -> bool:
    """Play audio file using available system player."""
    players = [
        ["mpv", "--no-video", "--really-quiet"],
        ["ffplay", "-nodisp", "-autoexit", "-loglevel", "quiet"],
        ["aplay"],
        ["afplay"],  # macOS
    ]

    for player_cmd in players:
        try:
            subprocess.run(
                player_cmd + [str(audio_path)],
                check=True,
                capture_output=True,
                timeout=30
            )
            return True
        except (subprocess.CalledProcessError, FileNotFoundError, subprocess.TimeoutExpired):
            continue

    return False


def speak(text: str = None) -> dict:
    """Generate and play French TTS audio."""
    global _last_audio_path

    if not text:
        # Repeat last audio
        if _last_audio_path and _last_audio_path.exists():
            if play_audio(_last_audio_path):
                return {"repeated": True}
            return {"repeated": False, "error": "Failed to play audio"}
        return {"repeated": False, "error": "No previous audio to repeat"}

    try:
        from gtts import gTTS
    except ImportError:
        return {"spoken": False, "error": "gTTS not installed"}

    # Generate audio file (cached by hash)
    audio_path = AUDIO_DIR / f"tts_{hash(text) & 0xffffffff}.mp3"

    if not audio_path.exists():
        tts = gTTS(text=text, lang='fr')
        tts.save(str(audio_path))

    _last_audio_path = audio_path

    if play_audio(audio_path):
        return {"spoken": True, "text": text}

    return {"spoken": False, "error": "No audio player available"}
