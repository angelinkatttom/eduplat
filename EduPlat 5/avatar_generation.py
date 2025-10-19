# Avatar Generation Service using OpenAI DALL-E 3
# Generates historically accurate portraits in consistent dark teal/turquoise style

import os
import requests
from typing import Dict, Optional
from openai import OpenAI

class AvatarGenerator:
    """Service for generating historical avatar portraits using DALL-E 3"""
    
    def __init__(self):
        self.openai_client = OpenAI(api_key=os.environ.get('OPENAI_API_KEY'))
        
        # Reference style: Dark teal/turquoise scientific visualization 
        # Inspired by Einstein portrait style - professional, educational, approachable
        self.base_style = """
        Professional historical portrait in dark teal and turquoise color scheme.
        Scientific visualization style with soft gradient background (deep teal to dark turquoise).
        Subject facing forward with clear facial features, neutral expression.
        Lighting from front-left creating subtle shadows.
        High-quality digital painting, photorealistic details.
        Educational and approachable aesthetic suitable for children aged 10-14.
        """
    
    def generate_historical_portrait(
        self, 
        character_name: str, 
        historical_period: str,
        character_description: str,
        additional_details: str = ""
    ) -> Dict:
        """
        Generate a historical portrait in the dark teal reference style
        
        Args:
            character_name: Name of the historical figure
            historical_period: Time period (e.g., "Ancient Egypt 1279-1213 BC")
            character_description: Physical and cultural description
            additional_details: Optional specific visual details
            
        Returns:
            Dictionary with image URL and metadata
        """
        
        # Construct detailed prompt for DALL-E 3
        prompt = f"""
        {self.base_style}
        
        Historical figure: {character_name}
        Period: {historical_period}
        Description: {character_description}
        {additional_details}
        
        Requirements:
        - Front-facing portrait, shoulders and head visible
        - Historically accurate clothing and accessories for the period
        - Dark teal gradient background (#0a4d4d to #1a6b6b)
        - Warm key light from left, soft fill light from right
        - Professional educational illustration style
        - No text or labels in the image
        - Suitable for video avatar animation (clear facial features)
        """
        
        try:
            response = self.openai_client.images.generate(
                model="dall-e-3",
                prompt=prompt.strip(),
                n=1,
                size="1024x1024",
                quality="hd",
                style="natural"  # Natural photorealistic style
            )
            
            image_url = response.data[0].url
            revised_prompt = response.data[0].revised_prompt
            
            return {
                "success": True,
                "image_url": image_url,
                "revised_prompt": revised_prompt,
                "character_name": character_name,
                "period": historical_period
            }
            
        except Exception as e:
            return {
                "success": False,
                "error": str(e),
                "character_name": character_name
            }
    
    def download_and_save_avatar(self, image_url: str, filename: str) -> Dict:
        """
        Download generated image and save to local storage
        
        Args:
            image_url: URL of the generated image
            filename: Destination filename (e.g., "cleopatra_avatar.png")
            
        Returns:
            Dictionary with save result
        """
        try:
            response = requests.get(image_url, timeout=30)
            response.raise_for_status()
            
            # Save to static/images/avatars/
            save_path = f"static/images/avatars/{filename}"
            
            with open(save_path, 'wb') as f:
                f.write(response.content)
            
            return {
                "success": True,
                "local_path": save_path,
                "filename": filename
            }
            
        except Exception as e:
            return {
                "success": False,
                "error": str(e)
            }
    
    def generate_avatar_batch(self, characters: list) -> list:
        """
        Generate multiple avatars in batch
        
        Args:
            characters: List of character dictionaries with name, period, description
            
        Returns:
            List of generation results
        """
        results = []
        
        for char in characters:
            print(f"Generating avatar for {char['name']}...")
            
            result = self.generate_historical_portrait(
                character_name=char['name'],
                historical_period=char['period'],
                character_description=char['description'],
                additional_details=char.get('details', '')
            )
            
            if result['success']:
                # Download and save
                filename = f"{char['id']}_avatar.png"
                save_result = self.download_and_save_avatar(
                    result['image_url'], 
                    filename
                )
                result['save_result'] = save_result
            
            results.append(result)
        
        return results


# Pre-defined characters for the educational platform
CHARACTERS_TO_GENERATE = [
    {
        "id": "cleopatra",
        "name": "Клеопатра VII",
        "period": "Древний Египет, 51-30 до н.э.",
        "description": "Последняя царица династии Птолемеев, известная своим интеллектом и дипломатическими способностями. Египетская прическа с золотым украшением, традиционный макияж с подведенными глазами.",
        "details": "Elegant Egyptian royal attire with gold jewelry, uraeus crown symbol, confident expression"
    },
    {
        "id": "pericles",
        "name": "Перикл",
        "period": "Древняя Греция, 495-429 до н.э.",
        "description": "Афинский государственный деятель эпохи расцвета демократии. Борода по греческой моде, классическая тога, мудрый взгляд философа.",
        "details": "Classical Greek chiton and himation, laurel wreath, dignified statesman appearance"
    },
    {
        "id": "alexander_great",
        "name": "Александр Македонский",
        "period": "Древняя Греция, 356-323 до н.э.",
        "description": "Великий полководец, создатель крупнейшей империи древности. Молодой царь с решительным взглядом, греко-македонские доспехи.",
        "details": "Greek armor with royal purple cloak, short hair in Alexander style, heroic expression"
    },
    {
        "id": "leonardo",
        "name": "Леонардо да Винчи",
        "period": "Эпоха Возрождения, 1452-1519",
        "description": "Гений Возрождения: художник, изобретатель, ученый. Длинные волосы, борода, проницательный взгляд мыслителя.",
        "details": "Renaissance clothing with beret, wise elderly appearance, thoughtful expression"
    },
    {
        "id": "nefertiti",
        "name": "Нефертити",
        "period": "Древний Египет, 1370-1330 до н.э.",
        "description": "Великая царица Египта, символ красоты древнего мира. Знаменитая высокая корона, изящный профиль, элегантные украшения.",
        "details": "Famous tall blue crown, elegant Egyptian jewelry, graceful features, royal dignity"
    }
]


def generate_all_avatars():
    """Utility function to generate all predefined avatars"""
    generator = AvatarGenerator()
    results = generator.generate_avatar_batch(CHARACTERS_TO_GENERATE)
    
    print("\n=== Avatar Generation Summary ===")
    for result in results:
        if result['success']:
            print(f"✓ {result['character_name']}: Success")
            if 'save_result' in result and result['save_result']['success']:
                print(f"  Saved to: {result['save_result']['local_path']}")
        else:
            print(f"✗ {result['character_name']}: {result['error']}")
    
    return results


if __name__ == "__main__":
    # Test generation
    print("Starting avatar generation...")
    generate_all_avatars()
