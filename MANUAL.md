# voice.ai API Manual (condensed)

Verified 2026-12-12. Full details in SKILL.md.

- Base: `https://dev.voice.ai/api/v1`
- Auth header: `Authorization: Bearer YOUR_API_KEY`
- API key: dashboard -> Developers -> API Keys. Free tier can create a key,
  no card required. Shown once: store it in a secret vault or environment
  variable. Never paste it in chat, never commit it.
- Generate: `POST /tts/speech`. `text` required, `voice_id` for a fixed
  character, `audio_format` default mp3, `temperature` 1, `top_p` 0.8,
  `model` voiceai-tts-v1-latest, `language` en. Returns binary audio
  synchronously.
- List voices: `GET /tts/voices` returns official/owned voices only, not
  Voice Universe community voices. Search/limit/offset parameters are ignored.
- Capture a community voice: select it in the web Text to Speech UI, then read
  localStorage `new-voice-settings-storage.selectedVoiceId`. Verify with
  `GET /tts/voice/{id}` (status AVAILABLE), register it, then generate via
  API. Verified with the Iron Man community voice.
- Limits: the API does not support Chinese (11 languages, no `zh`). Free tier:
  5,000 credits/month, 500 characters per conversion, no instant clones.
  Roughly 1,000 credits = 1 minute of TTS. Check which credit pool is charged
  before bulk work.
- Clone: `POST /tts/clone-voice`, multipart, max 7.5 MB, 10-60s clean
  single-speaker sample, prefer PRIVATE. Poll until AVAILABLE.
- Streaming: HTTP `/tts/speech/stream`, WebSocket `/tts/stream` and
  `/multi-stream`. Batch dubbing: the synchronous endpoint is enough.
- Pitfalls: default urllib User-Agent gets Cloudflare 403 `error code: 1010`;
  send a browser UA. Success returns binary audio, failure returns JSON:
  check the status code first.
- Fixed characters: only `text` and `voice_id` change per line. Lock every
  other parameter or the voice drifts.

Reference: https://voice.ai/docs/guides/text-to-speech/quickstart
