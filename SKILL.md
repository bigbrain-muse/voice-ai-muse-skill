---
name: voice-ai-fixed-voices
description: Call the voice.ai TTS API with fixed character voices. Capture community voice_id values from the web UI, register them, and generate English lines via API.
---

# voice.ai Fixed Voices (Muse skill)

Verified 2026-12-12 by Big Brain with Muse.

## What this does

Pick a few character voices once, register their `voice_id`, then generate
every line through the voice.ai API with locked parameters. No web clicking
per line.

## Key limits (read first)

1. **No Chinese.** API languages: en, ca, sv, es, fr, de, it, pt, pl, ru, nl.
   No `zh`. Chinese lines need the web/desktop route or another service.
2. **List endpoint does not show community voices.**
   `GET /api/v1/tts/voices` returns official/owned voices only.
   Voice Universe community voices (e.g. Iron Man) are not listed,
   but their `voice_id` works in generation once captured (verified).
3. **Credit pools may differ.** Voice Universe coins vs TTS credits:
   check balance around a generation before bulk work.
4. Desktop client is Windows-only. On Mac use the web version.

## Capture a community voice_id

1. Log in at voice.ai, open Text to Speech.
2. Select the voice you want (search lives in the Select Voice dialog).
3. In browser DevTools console / page JS, read:
   `JSON.parse(localStorage.getItem('new-voice-settings-storage')).state.selectedVoiceId`
   (exact shape may vary; look for `selectedVoiceId`).
4. Verify: `GET /api/v1/tts/voice/{voice_id}` should return
   status AVAILABLE.
5. Register it in the table below. Never re-capture per line.

## API submission

- Base: `https://dev.voice.ai/api/v1`
- Auth: `Authorization: Bearer YOUR_API_KEY`
  Create key: voice.ai dashboard → Developers → API Keys.
  Free tier can create a key, no card required (verified 2026-12-12).
  Key is shown once. Store it in a secret vault / environment variable.
  Never commit it, never paste it in chat.
- Generate: `POST /tts/speech`, JSON body, returns binary audio.

```json
{
  "text": "I am Big Brain.",
  "voice_id": "VOICE_ID_HERE",
  "audio_format": "mp3",
  "temperature": 1,
  "top_p": 0.8,
  "model": "voiceai-tts-v1-latest",
  "language": "en"
}
```

Fixed-character rule: only `text` and `voice_id` change per line.
Lock temperature/top_p/model/language per character or the voice drifts.

## Helper

`bin/client.py` — stdlib only. Key from env `VOICEAI_API_KEY`.

```bash
export VOICEAI_API_KEY=...   # from your secret vault, not from chat
python3 bin/client.py voices
python3 bin/client.py models
python3 bin/client.py voice <voice_id>
python3 bin/client.py speech --text "I am Big Brain." \
  --voice-id <voice_id> --out out.mp3
```

Pitfall: default urllib User-Agent gets Cloudflare 403 `error code: 1010`.
Helper sends a browser UA. Do not remove it.
Success returns binary audio, failure returns JSON: check status first.

## Fixed voice registry (template)

| Character | voice_id | Source | model | language | temperature | top_p | Notes |
|---|---|---|---|---|---|---|---|
| Iron Man (example, verified 2026-12-12) | 47f155db-891c-4c5d-a5cf-08582b53d562 | community | voiceai-tts-v1-latest | en | 1 | 0.8 | API generation verified |
| Your character | | community/clone | | en | 1 | 0.8 | |

## Other endpoints

- Clone: `POST /tts/clone-voice` multipart, ≤7.5MB, 10–60s clean sample,
  prefer PRIVATE. Async: poll `GET /tts/voice/{id}` until AVAILABLE.
  Free tier: no instant clones.
- Streaming: `POST /tts/speech/stream`, WebSocket
  `wss://dev.voice.ai/api/v1/tts/stream` and `/multi-stream`.
  Batch dubbing: synchronous endpoint is enough.
- Models: `GET /api/v1/models`. Pin dated model versions for long-term
  characters if voice stability matters more than updates.

See `MANUAL.md` for the condensed manual.
