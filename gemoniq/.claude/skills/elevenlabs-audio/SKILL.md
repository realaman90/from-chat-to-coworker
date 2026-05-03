---
name: elevenlabs-audio
description: Generate voiceovers, background music, and sound effects using ElevenLabs API. Text-to-speech with 10,000+ voices, AI music composition, and cinematic sound effects. Use when user needs audio for videos, ads, podcasts, or any voice/music/SFX generation.
user-invocable: true
---

# ElevenLabs Audio Skill

Generate professional voiceovers, background music, and sound effects using the ElevenLabs API.

## Authentication
- **Header**: `xi-api-key: YOUR_API_KEY`
- **Base URL**: `https://api.elevenlabs.io`
- User must provide their API key. Store it for the session.

## 1. Text-to-Speech (Voiceover)

**Endpoint**: `POST /v1/text-to-speech/{voice_id}`

### Quick Example
```bash
curl -X POST "https://api.elevenlabs.io/v1/text-to-speech/{voice_id}" \
  -H "xi-api-key: YOUR_API_KEY" \
  -H "Content-Type: application/json" \
  -o output.mp3 \
  -d '{
    "text": "Your voiceover text here",
    "model_id": "eleven_multilingual_v2",
    "voice_settings": {
      "stability": 0.5,
      "similarity_boost": 0.75,
      "style": 0.5,
      "speed": 1.0
    }
  }'
```

### Parameters

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| voice_id | string (path) | Yes | Voice ID from voice library |
| text | string | Yes | Text to convert to speech |
| model_id | string | No | `eleven_multilingual_v2` (default), `eleven_flash_v2_5` (low latency), `eleven_v3` (newest) |
| output_format | string (query) | No | `mp3_44100_128` (default), `pcm_44100`, `ulaw_8000` |
| voice_settings.stability | float | No | 0-1, higher = more consistent |
| voice_settings.similarity_boost | float | No | 0-1, higher = closer to original voice |
| voice_settings.style | float | No | 0-1, style exaggeration |
| voice_settings.speed | float | No | 0.5-2.0, speech speed |
| language_code | string | No | Auto-detected, or specify: en, es, fr, de, etc. |

### Models
- **eleven_v3**: Newest, 70+ languages, 5,000 char limit
- **eleven_multilingual_v2**: 29 languages, 10,000 char limit
- **eleven_flash_v2_5**: 32 languages, ~75ms latency, 40,000 char limit

### Response
Binary audio file (`application/octet-stream`). Save directly to file with `-o output.mp3`.

### List Available Voices
```bash
curl "https://api.elevenlabs.io/v1/voices" -H "xi-api-key: YOUR_API_KEY"
```

### Popular Voice IDs
Get voices via the list endpoint. Common categories:
- Professional narrators, warm conversational, dramatic, energetic
- Clone custom voices from audio samples

## 2. Music Generation (Background Music)

**Endpoint**: `POST /v1/music`

### Quick Example (Prompt-based)
```bash
curl -X POST "https://api.elevenlabs.io/v1/music" \
  -H "xi-api-key: YOUR_API_KEY" \
  -H "Content-Type: application/json" \
  -o music.mp3 \
  -d '{
    "prompt": "Upbeat electronic pop track with driving beat, perfect for a product commercial",
    "music_length_ms": 15000,
    "model_id": "music_v1",
    "force_instrumental": true
  }'
```

### Structured Composition Example
```bash
curl -X POST "https://api.elevenlabs.io/v1/music" \
  -H "xi-api-key: YOUR_API_KEY" \
  -H "Content-Type: application/json" \
  -o music.mp3 \
  -d '{
    "composition_plan": {
      "positive_global_styles": ["cinematic", "epic", "orchestral"],
      "negative_global_styles": ["lo-fi", "distorted"],
      "sections": [
        {
          "section_name": "intro",
          "positive_local_styles": ["soft", "building"],
          "duration_ms": 5000
        },
        {
          "section_name": "main",
          "positive_local_styles": ["powerful", "driving"],
          "duration_ms": 8000
        },
        {
          "section_name": "outro",
          "positive_local_styles": ["resolving", "fade"],
          "duration_ms": 2000
        }
      ]
    },
    "model_id": "music_v1",
    "force_instrumental": true
  }'
```

### Parameters

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| prompt | string | No* | Text description of desired music (*mutually exclusive with composition_plan) |
| composition_plan | object | No* | Structured multi-section composition |
| music_length_ms | int | No | 3000-600000ms (only with prompt mode) |
| model_id | string | No | `music_v1` |
| force_instrumental | bool | No | true = no vocals |
| respect_sections_durations | bool | No | true = exact section timing |
| output_format | string (query) | No | `mp3_44100_128` default |

### Streaming Music
`POST /v1/music/stream` - Same params, returns `text/event-stream`

## 3. Sound Effects Generation (SFX)

**Endpoint**: `POST /v1/sound-generation`

### Quick Example
```bash
curl -X POST "https://api.elevenlabs.io/v1/sound-generation" \
  -H "xi-api-key: YOUR_API_KEY" \
  -H "Content-Type: application/json" \
  -o sfx.mp3 \
  -d '{
    "text": "Refreshing soda can opening with fizz and pour into glass with ice",
    "duration_seconds": 3,
    "prompt_influence": 0.5
  }'
```

### Parameters

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| text | string | Yes | Description of the sound effect |
| model_id | string | No | `eleven_text_to_sound_v2` |
| duration_seconds | float | No | 0.5-30 seconds (auto if omitted) |
| prompt_influence | float | No | 0-1 (default 0.3), how closely to follow prompt |
| loop | bool | No | Seamless looping (v2 model only) |
| output_format | string (query) | No | `mp3_44100_128` default |

### Response
Binary audio file. Save directly to file.

## Workflow for Ad Audio

### Step 1: Generate Voiceover
```bash
# List voices to find the right one
curl "https://api.elevenlabs.io/v1/voices" -H "xi-api-key: $KEY" | python3 -m json.tool

# Generate voiceover
curl -X POST "https://api.elevenlabs.io/v1/text-to-speech/{voice_id}" \
  -H "xi-api-key: $KEY" -H "Content-Type: application/json" \
  -o voiceover.mp3 \
  -d '{"text": "Pepsi. The choice of a new generation.", "model_id": "eleven_multilingual_v2"}'
```

### Step 2: Generate Background Music
```bash
curl -X POST "https://api.elevenlabs.io/v1/music" \
  -H "xi-api-key: $KEY" -H "Content-Type: application/json" \
  -o bgmusic.mp3 \
  -d '{"prompt": "Energetic upbeat summer pop track for beverage commercial", "music_length_ms": 15000, "force_instrumental": true}'
```

### Step 3: Generate Sound Effects
```bash
curl -X POST "https://api.elevenlabs.io/v1/sound-generation" \
  -H "xi-api-key: $KEY" -H "Content-Type: application/json" \
  -o sfx_can_open.mp3 \
  -d '{"text": "Crisp soda can opening with refreshing fizz", "duration_seconds": 2}'
```

### Step 4: Mix with ffmpeg
```bash
# Overlay SFX at 2s mark, lower music volume, add voiceover at 10s
ffmpeg -i bgmusic.mp3 -i sfx_can_open.mp3 -i voiceover.mp3 \
  -filter_complex "[0]volume=0.3[bg];[1]adelay=2000|2000[sfx];[2]adelay=10000|10000[vo];[bg][sfx][vo]amix=inputs=3:duration=longest" \
  -t 15 final_audio.mp3
```

## Credits & Billing
- TTS: 1 credit per character
- Music: Credits per second of audio
- SFX: Credits per generation
- Monthly credit reset with 2-month rollover
