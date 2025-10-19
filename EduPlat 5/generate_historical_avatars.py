import os
import openai
import requests
from pathlib import Path

client = openai.OpenAI(api_key=os.environ.get('OPENAI_API_KEY'))

# Historical figures for lessons 11-20 and early lessons
avatars = [
    # Mesopotamia (lessons 15-16)
    {
        "filename": "hammurabi.png",
        "name": "Царь Хаммурапи",
        "prompt": "Ancient Babylonian King Hammurabi, realistic historical portrait based on Louvre stele relief, wearing royal Mesopotamian headdress and ceremonial beard, solemn wise expression, dark teal educational color palette, museum-quality historical illustration"
    },
    {
        "filename": "gilgamesh.png", 
        "name": "Гильгамеш",
        "prompt": "Gilgamesh legendary Sumerian hero, muscular warrior with long beard and curly hair, based on ancient Mesopotamian relief sculptures, holding symbolic objects, heroic pose, dark teal educational style"
    },
    {
        "filename": "sumerian_priest.png",
        "name": "Шумерский жрец",
        "prompt": "Ancient Sumerian priest scholar, bald head with ritual markings, holding clay tablet with cuneiform writing, traditional Mesopotamian robes, wise elderly expression, dark teal educational illustration"
    },
    # India (lessons 24, 26)
    {
        "filename": "buddha_historical.png",
        "name": "Будда Гаутама",
        "prompt": "Buddha Siddhartha Gautama, serene peaceful expression based on Gandhara sculpture style, meditation pose with symbolic hand gesture (mudra), simple robes, enlightened calm face, dark teal educational color palette"
    },
    {
        "filename": "ashoka.png",
        "name": "Правитель Ашока", 
        "prompt": "Emperor Ashoka of India, royal Indian ruler with traditional turban and royal attire, wise compassionate expression, based on ancient Indian art, dark teal educational illustration style"
    },
    {
        "filename": "brahmin_priest.png",
        "name": "Брахман-жрец",
        "prompt": "Ancient Indian Brahmin priest, sacred thread across shoulder, traditional white dhoti, holding Vedic scripture, serene scholarly expression, based on classical Indian sculpture, dark teal educational palette"
    },
    # China (lessons 25, 26)
    {
        "filename": "confucius_historical.png",
        "name": "Конфуций",
        "prompt": "Confucius ancient Chinese philosopher, wise elderly scholar with long beard and traditional silk robes, holding scroll or teaching tablet, serene contemplative expression, based on Tang dynasty portraits, dark teal educational style"
    },
    {
        "filename": "chinese_emperor.png",
        "name": "Китайский император",
        "prompt": "Ancient Chinese Emperor 'Son of Heaven', ornate dragon-embroidered imperial yellow robes, ceremonial headdress, dignified powerful expression, based on Han dynasty art, dark teal educational color palette"
    },
    {
        "filename": "sun_tzu.png",
        "name": "Сунь-Цзы",
        "prompt": "Sun Tzu Chinese military strategist, wise general with traditional Chinese armor and scholarly robes, holding bamboo slips of 'Art of War', contemplative tactical expression, dark teal educational illustration"
    },
    {
        "filename": "cai_lun.png",
        "name": "Цай Лунь",
        "prompt": "Cai Lun inventor of paper in ancient China, scholarly official holding sheets of newly invented paper, traditional Chinese robes, innovative intelligent expression, based on Han dynasty art, dark teal educational style"
    },
    # Greece (lessons 32, 38, 39, 46)
    {
        "filename": "pericles_historical.png",
        "name": "Перикл",
        "prompt": "Pericles Athenian leader, noble statesman with Corinthian helmet pushed back on head, based on British Museum marble bust, classical Greek idealized features, dignified democratic leader expression, dark teal educational palette"
    },
    {
        "filename": "socrates_historical.png",
        "name": "Сократ",
        "prompt": "Socrates Greek philosopher, characteristic features based on Louvre bust - balding head, broad flat nose, thick beard, wise questioning expression, simple Greek chiton robe, dark teal educational illustration style"
    },
    {
        "filename": "plato_historical.png",
        "name": "Платон",
        "prompt": "Plato Greek philosopher, elderly scholar with flowing beard, holding philosophical scroll, thoughtful intellectual expression, classical Greek robes, based on ancient sculptures, dark teal educational color palette"
    },
    {
        "filename": "aristotle_historical.png",
        "name": "Аристотель",
        "prompt": "Aristotle Greek philosopher, mature scholar with neat beard, holding scientific instruments or scroll, analytical wise expression, classical Greek himation robes, based on Palazzo Altemps bust, dark teal educational style"
    },
    {
        "filename": "homer_historical.png",
        "name": "Гомер",
        "prompt": "Homer ancient Greek poet, blind elderly bard with long flowing beard and hair, traditional Greek robes, holding lyre or scroll, inspired poetic expression, based on British Museum bust, dark teal educational illustration"
    },
    {
        "filename": "alexander_historical.png",
        "name": "Александр Македонский",
        "prompt": "Alexander the Great, youthful conquering king with characteristic lion-mane hair swept back, based on Lysippos sculptures and Pompeii mosaic, royal Macedonian armor and cloak, determined visionary expression, dark teal educational palette"
    },
    {
        "filename": "leonidas.png",
        "name": "Леонид",
        "prompt": "King Leonidas of Sparta, brave Spartan warrior king with crimson cloak and bronze helmet, muscular build, determined heroic expression, based on ancient Greek military art, dark teal educational style"
    },
    {
        "filename": "solon.png",
        "name": "Солон",
        "prompt": "Solon Athenian lawgiver, wise elderly statesman with Greek robes, holding legal scroll or tablet, just fair expression, based on classical Greek portraits, dark teal educational color palette"
    },
    {
        "filename": "phidias.png",
        "name": "Фидий",
        "prompt": "Phidias ancient Greek sculptor, master artist holding sculptor's tools and measuring instruments, standing near miniature version of Zeus statue, creative dignified expression, Greek chiton, dark teal educational illustration"
    },
    {
        "filename": "philip_ii.png",
        "name": "Филипп II Македонский",
        "prompt": "Philip II of Macedon, battle-scarred king with one damaged eye, royal Macedonian armor and purple cloak, stern military leader expression, father of Alexander, based on Vergina tomb artifacts, dark teal educational style"
    },
    {
        "filename": "darius_iii.png",
        "name": "Дарий III",
        "prompt": "Darius III Persian king, ornate Persian royal attire with tiara crown, elaborate robes with gold embroidery, dignified but anxious expression, based on Alexander mosaic and Persian reliefs, dark teal educational palette"
    },
]

# Create directory
Path("static/historical_avatars").mkdir(parents=True, exist_ok=True)

print("Generating historical avatar images with DALL-E...")

for avatar in avatars:
    print(f"\nGenerating: {avatar['name']} ({avatar['filename']})")
    
    try:
        response = client.images.generate(
            model="dall-e-3",
            prompt=avatar['prompt'],
            size="1024x1024",
            quality="standard",
            n=1
        )
        
        image_url = response.data[0].url
        print(f"Generated URL: {image_url}")
        
        # Download image
        img_response = requests.get(image_url)
        if img_response.status_code == 200:
            filepath = f"static/historical_avatars/{avatar['filename']}"
            with open(filepath, 'wb') as f:
                f.write(img_response.content)
            print(f"✓ Saved: {filepath}")
        else:
            print(f"✗ Failed to download")
            
    except Exception as e:
        print(f"✗ Error: {e}")

print("\n✅ All historical avatars generated!")
