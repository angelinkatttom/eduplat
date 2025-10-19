import requests
from pathlib import Path

# Create directory
Path("static/historical_avatars").mkdir(parents=True, exist_ok=True)

# Historical avatar images from Wikimedia Commons (public domain)
avatars = {
    "hammurabi.jpg": "https://upload.wikimedia.org/wikipedia/commons/thumb/2/23/P1050763_Louvre_code_Hammurabi_face_rwk.JPG/800px-P1050763_Louvre_code_Hammurabi_face_rwk.JPG",
    "buddha_gandhara.jpg": "https://upload.wikimedia.org/wikipedia/commons/thumb/b/b6/Gandhara_Buddha_%28tnm%29.jpeg/600px-Gandhara_Buddha_%28tnm%29.jpeg",
    "confucius.jpg": "https://upload.wikimedia.org/wikipedia/commons/thumb/e/ef/Half_Portraits_of_the_Great_Sage_and_Virtuous_Men_of_Old_-_Confucius_-_WGA.jpg/600px-Half_Portraits_of_the_Great_Sage_and_Virtuous_Men_of_Old_-_Confucius_-_WGA.jpg",
    "pericles.jpg": "https://upload.wikimedia.org/wikipedia/commons/thumb/0/00/Pericles_Pio-Clementino_Inv269_n2.jpg/600px-Pericles_Pio-Clementino_Inv269_n2.jpg",
    "socrates.jpg": "https://upload.wikimedia.org/wikipedia/commons/thumb/a/a4/Socrate_du_Louvre.jpg/600px-Socrate_du_Louvre.jpg",
    "alexander.jpg": "https://upload.wikimedia.org/wikipedia/commons/thumb/e/e1/Alexander_the_Great_mosaic.jpg/600px-Alexander_the_Great_mosaic.jpg",
    "plato.jpg": "https://upload.wikimedia.org/wikipedia/commons/thumb/4/4a/Plato-raphael.jpg/600px-Plato-raphael.jpg",
    "aristotle.jpg": "https://upload.wikimedia.org/wikipedia/commons/thumb/a/ae/Aristotle_Altemps_Inv8575.jpg/600px-Aristotle_Altemps_Inv8575.jpg",
    "homer.jpg": "https://upload.wikimedia.org/wikipedia/commons/thumb/1/1c/Homer_British_Museum.jpg/600px-Homer_British_Museum.jpg",
    "leonidas.jpg": "https://upload.wikimedia.org/wikipedia/commons/thumb/0/0e/Leonidas_I.jpg/600px-Leonidas_I.jpg",
    "solon.jpg": "https://upload.wikimedia.org/wikipedia/commons/thumb/c/c5/Solon_from_the_Nuremberg_Chronicle.jpg/600px-Solon_from_the_Nuremberg_Chronicle.jpg",
    "gilgamesh_relief.jpg": "https://upload.wikimedia.org/wikipedia/commons/thumb/6/61/Hero_with_lion_Dur-Sharrukin_Louvre_AO19862.jpg/600px-Hero_with_lion_Dur-Sharrukin_Louvre_AO19862.jpg",
    "ashoka_pillar.jpg": "https://upload.wikimedia.org/wikipedia/commons/thumb/6/63/AsokaKandahar.jpg/600px-AsokaKandahar.jpg",
    "brahmin_statue.jpg": "https://upload.wikimedia.org/wikipedia/commons/thumb/5/51/Brahmin_dating_from_the_6th-7th_century%2C_Civic_Museum%2C_Como.jpg/600px-Brahmin_dating_from_the_6th-7th_century%2C_Civic_Museum%2C_Como.jpg",
}

print("Downloading historical avatar images from Wikimedia Commons...")

for filename, url in avatars.items():
    try:
        print(f"Downloading {filename}...")
        response = requests.get(url, timeout=30)
        if response.status_code == 200:
            filepath = f"static/historical_avatars/{filename}"
            with open(filepath, 'wb') as f:
                f.write(response.content)
            print(f"✓ Saved: {filepath}")
        else:
            print(f"✗ Failed: {filename} (HTTP {response.status_code})")
    except Exception as e:
        print(f"✗ Error downloading {filename}: {e}")

print("\n✅ Done! All avatar images downloaded.")
