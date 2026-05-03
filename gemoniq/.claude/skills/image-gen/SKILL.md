---
name: image-gen
description: Generate images using Google Gemini API (gemini-3.1-flash-image-preview). Text-to-image and image editing with native multimodal output. Use when user needs product shots, scene images, character art, concept art, or any AI image generation.
user-invocable: true
---

# Image Generation Skill (Google Gemini)

Generate images using Google's Gemini API with native image output capabilities.

## Authentication
- **API Key**: Pass as query parameter `?key=YOUR_API_KEY`
- **Base URL**: `https://generativelanguage.googleapis.com/v1beta`
- **Model**: `gemini-2.0-flash-preview-image-generation` (production) or `gemini-2.0-flash-exp` (experimental)

## 1. Text-to-Image

### Quick Example
```bash
curl -s -X POST \
  "https://generativelanguage.googleapis.com/v1beta/models/gemini-2.0-flash-preview-image-generation:generateContent?key=YOUR_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "contents": [{
      "parts": [{"text": "Generate an image: A cinematic product shot of a Pepsi can on a reflective surface with dramatic lighting"}]
    }],
    "generationConfig": {
      "responseModalities": ["TEXT", "IMAGE"]
    }
  }' | jq -r '.candidates[0].content.parts[] | select(.inlineData) | .inlineData.data' | base64 -d > output.png
```

### With System Instruction (Style Control)
```bash
curl -s -X POST \
  "https://generativelanguage.googleapis.com/v1beta/models/gemini-2.0-flash-preview-image-generation:generateContent?key=YOUR_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "contents": [{
      "parts": [{"text": "Generate an image: Nordic forest at twilight, misty, cinematic color grading"}]
    }],
    "systemInstruction": {
      "parts": [{"text": "You are a professional cinematographer. Generate photorealistic, cinematic images with film grain, shallow depth of field, and dramatic lighting."}]
    },
    "generationConfig": {
      "responseModalities": ["TEXT", "IMAGE"]
    }
  }' | jq -r '.candidates[0].content.parts[] | select(.inlineData) | .inlineData.data' | base64 -d > output.png
```

## 2. Image Editing (Image + Text Input)

### Edit an Existing Image
```bash
# First base64-encode the input image
IMG_B64=$(base64 -i input.png)

curl -s -X POST \
  "https://generativelanguage.googleapis.com/v1beta/models/gemini-2.0-flash-preview-image-generation:generateContent?key=YOUR_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "contents": [{
      "parts": [
        {"inlineData": {"mimeType": "image/png", "data": "'"$IMG_B64"'"}},
        {"text": "Edit this image: make the sky a dramatic sunset with orange and purple tones"}
      ]
    }],
    "generationConfig": {
      "responseModalities": ["TEXT", "IMAGE"]
    }
  }' | jq -r '.candidates[0].content.parts[] | select(.inlineData) | .inlineData.data' | base64 -d > edited.png
```

### Character Consistency (Reference Image)
```bash
# Use a reference image to maintain character appearance
REF_B64=$(base64 -i reference_character.png)

curl -s -X POST \
  "https://generativelanguage.googleapis.com/v1beta/models/gemini-2.0-flash-preview-image-generation:generateContent?key=YOUR_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "contents": [{
      "parts": [
        {"inlineData": {"mimeType": "image/png", "data": "'"$REF_B64"'"}},
        {"text": "Generate an image of this exact same woman, same face and features, now standing in a modern glass laboratory, wearing a white lab coat, looking at holographic displays. Maintain her exact appearance."}
      ]
    }],
    "generationConfig": {
      "responseModalities": ["TEXT", "IMAGE"]
    }
  }' | jq -r '.candidates[0].content.parts[] | select(.inlineData) | .inlineData.data' | base64 -d > consistent_character.png
```

## 3. Response Parsing

The API returns a JSON response with parts. Image data is in `inlineData`:

```json
{
  "candidates": [{
    "content": {
      "parts": [
        {"text": "Here is the generated image..."},
        {"inlineData": {"mimeType": "image/png", "data": "BASE64_IMAGE_DATA"}}
      ]
    }
  }]
}
```

### Extract and Save Image (bash)
```bash
# Save image from response
RESPONSE=$(curl -s -X POST "https://generativelanguage.googleapis.com/v1beta/models/gemini-2.0-flash-preview-image-generation:generateContent?key=$GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -d "$PAYLOAD")

# Extract base64 image data and decode
echo "$RESPONSE" | jq -r '.candidates[0].content.parts[] | select(.inlineData) | .inlineData.data' | base64 -d > output.png
```

### Extract Text Description
```bash
echo "$RESPONSE" | jq -r '.candidates[0].content.parts[] | select(.text) | .text'
```

## Parameters

| Parameter | Type | Description |
|-----------|------|-------------|
| contents[].parts[].text | string | Prompt text. Prefix with "Generate an image:" for best results |
| contents[].parts[].inlineData | object | Input image for editing. `{mimeType, data}` |
| generationConfig.responseModalities | array | Must include `"IMAGE"`. Use `["TEXT", "IMAGE"]` for image + description |
| generationConfig.temperature | float | 0-2. Higher = more creative. Default: 1 |
| systemInstruction | object | Style/persona control for consistent output |

## Prompting Best Practices

### For Photorealistic Images
- Specify camera type: "shot on 35mm film", "DSLR photo", "medium format"
- Include lighting: "golden hour", "dramatic side lighting", "soft diffused light"
- Add film/color: "Kodak Portra 400", "desaturated Nordic noir palette"
- Mention depth: "shallow depth of field", "bokeh background"

### For Product Shots
- "Product photography of [item] on [surface] with [lighting]"
- Include material details: "condensation droplets", "reflective surface", "matte finish"

### For Cinematic Scenes
- Reference film styles: "Nordic noir", "Wes Anderson", "Roger Deakins lighting"
- Specify aspect ratio in prompt: "widescreen cinematic composition"
- Include atmosphere: "misty", "volumetric light", "smoke haze"

### For Character Consistency
- Provide a reference image as input
- Describe the character in detail in every prompt
- Use "this exact same person/character" when referencing input image
- Keep descriptions of unchanging features identical across prompts

## Supported Image Types
- **Input**: PNG, JPEG, WebP, GIF (as inlineData base64)
- **Output**: PNG (default from API)
- **Max input size**: 20MB per image
- **Multiple inputs**: Up to 10 images in a single request

## Rate Limits & Costs
- Free tier: 15 RPM, 1500 RPD
- Image generation consumes more tokens than text-only requests
- Each generated image ≈ 258 tokens

## Error Handling
- `SAFETY` block: Prompt triggered safety filters. Rephrase prompt.
- `RECITATION` block: Output too similar to training data. Modify prompt.
- No `inlineData` in response: Model chose text-only response. Add "Generate an image:" prefix.

## Workflow for Scene Generation

### Step 1: Generate Base Image
```bash
# Generate a scene image
curl -s -X POST "URL?key=$KEY" -H "Content-Type: application/json" \
  -d '{"contents":[{"parts":[{"text":"Generate an image: ..."}]}],"generationConfig":{"responseModalities":["TEXT","IMAGE"]}}' \
  | jq -r '.candidates[0].content.parts[] | select(.inlineData) | .inlineData.data' | base64 -d > scene.png
```

### Step 2: Upload for Video Generation
```bash
# Upload to freeimage.host for use with Seedance
IMG_B64=$(base64 -i scene.png)
curl -s -X POST "https://freeimage.host/api/1/upload" \
  -d "key=6d207e02198a847aa98d0a2a901485a1" \
  -d "action=upload" \
  -d "source=$IMG_B64" \
  -d "format=json" | jq -r '.image.url'
```

### Step 3: Use URL in Seedance Video Generation
Reference the uploaded image URL in the video generation prompt.
