import os
import openai
import requests
from pathlib import Path

client = openai.OpenAI(api_key=os.environ.get('OPENAI_API_KEY'))

lessons = [
    {
        "id": "lesson_8",
        "name": "Возникновение Древнеегипетского государства",
        "prompt": "Ancient Egyptian state formation: the Nile River with pyramids, palm trees, Egyptian farmers working in fertile fields, pharaoh in the distance, warm sunset colors, educational illustration style, dark teal color scheme"
    },
    {
        "id": "lesson_9",
        "name": "Общество Древнего Египта",
        "prompt": "Ancient Egyptian social hierarchy pyramid: pharaoh at top, priests and nobles in middle, farmers and craftsmen at bottom, Egyptian art style, hieroglyphics on sides, dark teal educational color palette"
    },
    {
        "id": "lesson_10",
        "name": "Общество Древнего Египта (продолжение)",
        "prompt": "Ancient Egyptian daily life: farmers working in fields by the Nile, craftsmen making pottery and tools, simple mud brick houses, papyrus plants, warm desert colors with dark teal accents, educational illustration"
    },
    {
        "id": "lesson_11",
        "name": "Расцвет Древнеегипетского государства",
        "prompt": "Ancient Egyptian golden age: Great Pyramids of Giza, Sphinx, pharaoh's chariot, Egyptian soldiers, construction workers building monuments, golden sunset, majestic and powerful atmosphere, dark teal educational style"
    },
    {
        "id": "lesson_12",
        "name": "Религия Древнего Египта",
        "prompt": "Ancient Egyptian religion: gods Ra (sun god with falcon head), Osiris (green mummified god), Anubis (jackal-headed god), Isis with wings, temple with hieroglyphics, mystical atmosphere, dark teal and gold colors, educational art style"
    },
    {
        "id": "lesson_13",
        "name": "Наука и искусство в Древнем Египте",
        "prompt": "Ancient Egyptian science and art: Egyptian scribe writing hieroglyphics on papyrus, mathematical calculations, medical instruments, beautiful wall paintings, columns with carvings, educational illustration, dark teal academic color scheme"
    },
    {
        "id": "lesson_14",
        "name": "Повторение по теме Древний Египет",
        "prompt": "Ancient Egyptian civilization summary: collage with pyramids, Sphinx, pharaoh, hieroglyphics scroll, Nile River, Egyptian gods symbols, all key elements of Egyptian culture combined, educational review style, dark teal color palette"
    }
]

# Create directory for images
Path("static/generated_images").mkdir(parents=True, exist_ok=True)

print("Generating images for Ancient Egypt lessons...")

for lesson in lessons:
    print(f"\nGenerating image for: {lesson['name']}")
    
    try:
        response = client.images.generate(
            model="dall-e-3",
            prompt=lesson['prompt'],
            size="1024x1024",
            quality="standard",
            n=1
        )
        
        image_url = response.data[0].url
        print(f"Generated: {image_url}")
        
        # Download image
        img_response = requests.get(image_url)
        if img_response.status_code == 200:
            filename = f"{lesson['id']}_egypt.png"
            filepath = f"static/generated_images/{filename}"
            
            with open(filepath, 'wb') as f:
                f.write(img_response.content)
            
            print(f"Saved to: {filepath}")
            print(f"Filename for data.py: {filename}")
        else:
            print(f"Failed to download image")
            
    except Exception as e:
        print(f"Error: {e}")

print("\n✅ Done! Update data.py with new filenames.")
