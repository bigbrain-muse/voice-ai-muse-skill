#!/usr/bin/env python3
"""voice.ai API helper. Key from VOICEAI_API_KEY env (secret vault). No key in code."""
import argparse, json, os, sys, urllib.request, urllib.error

BASE = "https://dev.voice.ai/api/v1"

class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args):
        raise RuntimeError("redirect refused, verify the endpoint")

def call(method, path, body=None):
    key = os.environ.get("VOICEAI_API_KEY")
    if not key:
        sys.exit("VOICEAI_API_KEY not set (load it from your secret vault)")
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(BASE + path, data=data, method=method)
    # Browser UA required: default urllib UA gets Cloudflare 403 error 1010.
    req.add_header("User-Agent", "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36")
    req.add_header("Accept", "application/json, audio/*")
    req.add_header("Authorization", f"Bearer {key}")
    if data:
        req.add_header("Content-Type", "application/json")
    try:
        with urllib.request.build_opener(NoRedirect()).open(req, timeout=120) as r:
            return r.status, r.headers.get_content_type(), r.read()
    except urllib.error.HTTPError as e:
        return e.code, e.headers.get_content_type() if e.headers else "", e.read()

def main():
    p = argparse.ArgumentParser()
    sub = p.add_subparsers(dest="cmd", required=True)
    sub.add_parser("voices")
    sub.add_parser("models")
    v = sub.add_parser("voice"); v.add_argument("voice_id")
    s = sub.add_parser("speech")
    s.add_argument("--text", required=True)
    s.add_argument("--voice-id")
    s.add_argument("--out", required=True)
    s.add_argument("--language", default="en")
    s.add_argument("--model", default="voiceai-tts-v1-latest")
    s.add_argument("--audio-format", default="mp3")
    s.add_argument("--temperature", type=float, default=1.0)
    s.add_argument("--top-p", type=float, default=0.8)
    a = p.parse_args()
    if a.cmd == "voices":
        status, ct, raw = call("GET", "/tts/voices")
    elif a.cmd == "models":
        status, ct, raw = call("GET", "/models")
    elif a.cmd == "voice":
        status, ct, raw = call("GET", f"/tts/voice/{a.voice_id}")
    else:
        body = {"text": a.text, "audio_format": a.audio_format, "temperature": a.temperature,
                "top_p": a.top_p, "model": a.model, "language": a.language}
        if a.voice_id:
            body["voice_id"] = a.voice_id
        status, ct, raw = call("POST", "/tts/speech", body)
        if status == 200 and not ct.startswith("application/json"):
            with open(a.out, "wb") as f:
                f.write(raw)
            print(json.dumps({"status": status, "content_type": ct, "bytes": len(raw), "out": a.out}))
            return
    print(json.dumps({"status": status, "content_type": ct,
                      "body": raw.decode("utf-8", "replace")[:4000]}))
    if status != 200:
        sys.exit(1)

if __name__ == "__main__":
    main()
