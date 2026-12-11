# voice-ai-muse-skill

Muse skill: fixed character voices via the voice.ai TTS API.

Capture community `voice_id` values from the voice.ai web UI
(localStorage `new-voice-settings-storage.selectedVoiceId`), register
them once, then generate every English line through the API with locked
parameters.

Verified 2026-12-12 by Big Brain  with Muse.
Note: voice.ai API does not support Chinese.

See [SKILL.md](SKILL.md) and [MANUAL.md](MANUAL.md).
Helper: `bin/client.py`, key from `VOICEAI_API_KEY` environment variable.
