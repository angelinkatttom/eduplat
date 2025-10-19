# Avatar Generation System Guide

## Overview

The educational platform uses a dual avatar system:
1. **Curated Historical Portraits** - High-quality portraits from Wikimedia Commons
2. **AI-Generated Avatars** - Consistent dark teal style portraits generated via DALL-E 3

## Reference Design Style

**Dark Teal Scientific Visualization**
- Inspired by professional educational materials
- Color scheme: Deep teal (#0a4d4d) to dark turquoise (#1a6b6b) gradient backgrounds
- Professional, approachable, suitable for ages 10-14
- Front-facing portraits optimized for D-ID video animation
- High-quality photorealistic digital painting style

## Generated Avatars (Dark Teal Style)

The following avatars use the AI-generated dark teal reference style:

### Ancient Egypt
- **Cleopatra VII** - Last pharaoh of Egypt, diplomat and polyglot
- **Nefertiti** - Great Queen, symbol of ancient beauty
- **Leonardo da Vinci** - Renaissance genius (moved to generated style)

### Ancient Greece
- **Pericles** - Athenian statesman, creator of democracy's golden age
- **Alexander the Great** - Macedonian conqueror, student of Aristotle

## Traditional Wikimedia Portraits

### Classical World
- Herodotus - Father of History
- Ramesses II - Great Pharaoh
- Caesar Augustus - First Roman Emperor
- Confucius - Chinese philosopher

### Medieval Era
- Charlemagne - Holy Roman Emperor
- Saladin - Arab military leader
- Marco Polo - Venetian explorer

### Russian History
- Rurik - Founder of Rurik Dynasty
- Alexander Nevsky - Russian Prince
- Dmitry Donskoy - Moscow Prince
- Ivan the Terrible - First Tsar
- Peter the Great - Russian Emperor

### Early Modern
- Napoleon Bonaparte - French Emperor

## Voice Mapping

Each avatar has a carefully selected Microsoft Azure Neural voice:

### Female Voices
- Cleopatra: en-US-JennyNeural (regal, confident)
- Nefertiti: en-US-AriaNeural (elegant, refined)

### Male Voices - Scholarly
- Herodotus: en-US-AriaNeural (authoritative historian)
- Confucius: en-US-DavisNeural (wise philosopher)
- Pericles: en-US-DavisNeural (thoughtful statesman)
- Leonardo: en-US-AndrewNeural (creative genius)

### Male Voices - Royal/Imperial
- Pharaoh Ramesses: en-US-BrandonNeural (ancient royalty)
- Caesar Augustus: en-US-EricNeural (imperial authority)
- Charlemagne: en-US-GuyNeural (commanding emperor)
- Napoleon: en-US-BrianNeural (military commander)

### Male Voices - Warriors
- Alexander the Great: en-US-BrianNeural (young conqueror)
- Saladin: en-US-TonyNeural (noble warrior)
- Alexander Nevsky: en-US-JasonNeural (heroic defender)
- Ivan the Terrible: en-US-TonyNeural (stern ruler)

## Generating New Avatars

### Using the Avatar Generator

```python
from avatar_generation import AvatarGenerator

generator = AvatarGenerator()

# Generate single avatar
result = generator.generate_historical_portrait(
    character_name="Клеопатра VII",
    historical_period="Древний Египет, 51-30 до н.э.",
    character_description="Последняя царица династии Птолемеев...",
    additional_details="Elegant Egyptian royal attire with gold jewelry"
)

# Download and save
if result['success']:
    save_result = generator.download_and_save_avatar(
        result['image_url'],
        "cleopatra_avatar.png"
    )
```

### Batch Generation

```python
from avatar_generation import generate_all_avatars

# Generate all predefined avatars
results = generate_all_avatars()
```

### Required Environment Variables

- `OPENAI_API_KEY` - OpenAI API key for DALL-E 3 access
- `DID_API_KEY` - D-ID API key for video generation

## Style Guidelines for New Avatars

When adding new historical figures, follow these principles:

1. **Historical Accuracy**
   - Clothing and accessories appropriate to time period
   - Cultural details specific to region/era
   - Realistic age and appearance

2. **Visual Consistency**
   - Dark teal gradient background (#0a4d4d to #1a6b6b)
   - Front-facing portrait, shoulders and head visible
   - Warm key light from left, soft fill from right
   - Clear facial features for D-ID animation

3. **Educational Suitability**
   - Approachable and non-threatening for children 10-14
   - Professional illustration style
   - No text or labels in image
   - Neutral to slightly positive expression

4. **Technical Requirements**
   - Size: 1024x1024 pixels
   - Quality: HD (DALL-E 3 'hd' quality setting)
   - Style: Natural photorealistic (not artistic/vivid)
   - Format: PNG for transparency support

## Integration with D-ID

Generated avatars are automatically optimized for D-ID video generation:
- Front-facing orientation
- Clear facial landmarks
- Good lighting for lip-sync
- Neutral expression baseline
- High-resolution source image

### Important: Public URL Requirement

**D-ID requires publicly accessible image URLs**. Local `/static/` paths will not work.

To use generated avatars with D-ID:

1. **Generate the avatar** using `AvatarGenerator`
2. **Upload to CDN/Cloud Storage** (options):
   - AWS S3 with public access
   - Cloudinary
   - ImgBB
   - GitHub Pages
   - Replit static hosting (if available)
3. **Update `did_service.py`** with the public URL:
   ```python
   "cleopatra": "https://your-cdn.com/cleopatra_avatar.png"
   ```

### Current Status

The following avatars use **temporary Wikimedia fallbacks** until dark teal versions are uploaded to CDN:
- Cleopatra (using public bust image)
- Nefertiti (using famous bust)
- Pericles (using ancient bust)
- Alexander the Great (using mosaic)
- Leonardo da Vinci (using Renaissance portrait)

**TODO**: Generate dark teal portraits → Upload to CDN → Update URLs in `did_service.py`

## Troubleshooting

### Common Issues

**Avatar generation fails**
- Check OPENAI_API_KEY is set correctly
- Verify API quota and billing status
- Review prompt for policy compliance

**D-ID video generation issues**
- Ensure image is front-facing
- Check image URL accessibility
- Verify DID_API_KEY configuration

**Style inconsistency**
- Use the base_style template from AvatarGenerator
- Maintain dark teal color references
- Keep lighting setup consistent

## Future Enhancements

- [ ] Add more diverse historical periods (Asian, African, Americas)
- [ ] Implement style variations (watercolor, sketch, oil painting)
- [ ] Create avatar customization UI for educators
- [ ] Support for animated avatar expressions
- [ ] Multi-language voice synthesis
