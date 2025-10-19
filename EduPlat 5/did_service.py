# D-ID API Service for Video Avatar Generation
# Creates talking head videos from static images and text

import os
import requests
import time
import json
from typing import Dict, Optional

class DIDService:
    """Service for generating talking avatar videos using D-ID API"""
    
    def __init__(self):
        self.api_key = os.environ.get("DID_API_KEY")
        self.base_url = "https://api.d-id.com"
        self.headers = {
            "Authorization": f"Basic {self.api_key}",
            "Content-Type": "application/json"
        }
    
    def create_talking_video(self, image_url: str, text: str, voice: str = "en-US-JennyNeural") -> Dict:
        """
        Create a talking video from image and text
        
        Args:
            image_url: URL or path to the avatar image
            text: Text that the avatar should speak
            voice: Voice type (default: en-US-JennyNeural)
            
        Returns:
            Dictionary with video creation result
        """
        
        if not self.api_key:
            return {
                "error": "D-ID API key not configured",
                "success": False,
                "fallback_video": "/static/videos/default_lesson.mp4"
            }
        
        # Enhanced payload for better speech and gestures
        payload = {
            "script": {
                "type": "text",
                "subtitles": "false",  # Remove subtitles as requested
                "provider": {
                    "type": "microsoft",
                    "voice_id": voice,
                    "voice_config": {
                        "style": "chat",
                        "pitch": "0Hz",
                        "rate": "0%"
                    }
                },
                "input": text[:250]  # Slightly longer text for better content
            },
            "config": {
                "fluent": "true",  # Enable fluent speech
                "pad_audio": "0.3",
                "align_driver": "true",
                "auto_match": "true",
                "motion_factor": "0.75",  # Moderate gestures
                "normalization_factor": "1.0",
                "sharpen": "true",
                "stitch": "true",
                "result_format": "mp4"
            },
            "source_url": image_url
        }
        
        try:
            # Send request to D-ID API
            response = requests.post(
                f"{self.base_url}/talks",
                headers=self.headers,
                json=payload,
                timeout=30
            )
            
            if response.status_code == 201:
                talk_data = response.json()
                talk_id = talk_data.get("id")
                
                if talk_id:
                    # Wait for video generation to complete
                    return self.wait_for_video_completion(talk_id)
                else:
                    return {"error": "No talk ID returned", "success": False}
                    
            else:
                return {
                    "error": f"API request failed: {response.status_code} - {response.text}",
                    "success": False
                }
                
        except requests.RequestException as e:
            return {
                "error": f"Request failed: {str(e)}",
                "success": False
            }
        except Exception as e:
            return {
                "error": f"Unexpected error: {str(e)}",
                "success": False
            }
    
    def wait_for_video_completion(self, talk_id: str, max_wait_time: int = 120) -> Dict:
        """
        Wait for video generation to complete and return the result
        
        Args:
            talk_id: ID of the talk/video being generated
            max_wait_time: Maximum time to wait in seconds
            
        Returns:
            Dictionary with video generation result
        """
        
        start_time = time.time()
        
        while time.time() - start_time < max_wait_time:
            try:
                # Check status of video generation
                response = requests.get(
                    f"{self.base_url}/talks/{talk_id}",
                    headers=self.headers,
                    timeout=10
                )
                
                if response.status_code == 200:
                    talk_status = response.json()
                    status = talk_status.get("status")
                    
                    if status == "done":
                        video_url = talk_status.get("result_url")
                        return {
                            "success": True,
                            "video_url": video_url,
                            "talk_id": talk_id,
                            "status": "completed"
                        }
                    elif status == "error":
                        return {
                            "error": f"Video generation failed: {talk_status.get('error', 'Unknown error')}",
                            "success": False
                        }
                    elif status in ["created", "started"]:
                        # Still processing, wait a bit more
                        time.sleep(5)
                        continue
                    else:
                        return {
                            "error": f"Unknown status: {status}",
                            "success": False
                        }
                else:
                    return {
                        "error": f"Status check failed: {response.status_code}",
                        "success": False
                    }
                    
            except requests.RequestException as e:
                return {
                    "error": f"Status check request failed: {str(e)}",
                    "success": False
                }
        
        # Timeout reached
        return {
            "error": f"Video generation timed out after {max_wait_time} seconds",
            "success": False,
            "talk_id": talk_id
        }
    
    def create_avatar_video_for_lesson(self, avatar_id: str, lesson_title: str, speech_text: str) -> Dict:
        """
        Create a video for a specific avatar and lesson
        
        Args:
            avatar_id: ID of the avatar to use
            lesson_title: Title of the lesson
            speech_text: Text for the avatar to speak
            
        Returns:
            Dictionary with video creation result
        """
        
        # Map avatar IDs to image URLs
        avatar_images = {
            "herodotus": "/static/images/avatars/herodotus_avatar.png",
            "suleiman": "/static/images/avatars/suleiman_avatar.png",
            "dmitry": "/static/images/avatars/dmitry_avatar.png",
            "rurik": "/static/images/avatars/rurik_avatar.png",
            "ivan_terrible": "/static/images/avatars/ivan_avatar.png",
            "alexander_nevsky": "/static/images/avatars/alexander_avatar.png"
        }
        
        avatar_image = avatar_images.get(avatar_id, avatar_images["herodotus"])
        
        # Carefully curated FRONT-FACING portraits for maximum D-ID effectiveness
        # All selected for clear facial features, direct gaze, and historical accuracy
        # NOTE: D-ID requires publicly accessible URLs - local paths won't work
        # TODO: Upload generated avatars to CDN/S3 and update URLs below
        public_avatar_urls = {
            # Classical World
            "herodotus": "https://upload.wikimedia.org/wikipedia/commons/thumb/6/6f/Herodotos_Met_91.8.jpg/800px-Herodotos_Met_91.8.jpg",
            "pharaoh_ramesses": "https://upload.wikimedia.org/wikipedia/commons/thumb/e/e3/Ramesses_II_mummy_head.jpg/600px-Ramesses_II_mummy_head.jpg",
            # Cleopatra - Temporary fallback to public bust image (TODO: replace with generated dark teal portrait)
            "cleopatra": "https://upload.wikimedia.org/wikipedia/commons/thumb/3/3e/Kleopatra-VII.-Altes-Museum-Berlin1.jpg/600px-Kleopatra-VII.-Altes-Museum-Berlin1.jpg",
            # Nefertiti - Temporary fallback to famous bust (TODO: replace with generated dark teal portrait)
            "nefertiti": "https://upload.wikimedia.org/wikipedia/commons/thumb/0/0a/Nofretete_Neues_Museum.jpg/600px-Nofretete_Neues_Museum.jpg",
            "caesar_augustus": "https://upload.wikimedia.org/wikipedia/commons/thumb/5/5c/Augustus_Bevilacqua_Glyptothek_Munich_317.jpg/800px-Augustus_Bevilacqua_Glyptothek_Munich_317.jpg",
            # Pericles - Public ancient bust
            "pericles": "https://upload.wikimedia.org/wikipedia/commons/thumb/0/09/Pericles_Pio-Clementino_Inv269_n2.jpg/600px-Pericles_Pio-Clementino_Inv269_n2.jpg",
            # Alexander the Great - Public ancient bust
            "alexander_great": "https://upload.wikimedia.org/wikipedia/commons/thumb/e/e1/Alexander_the_Great_mosaic.jpg/600px-Alexander_the_Great_mosaic.jpg",
            "confucius": "https://upload.wikimedia.org/wikipedia/commons/thumb/1/1c/Konfuzius-1770.jpg/600px-Konfuzius-1770.jpg",
            
            # Medieval Era  
            "charlemagne": "https://upload.wikimedia.org/wikipedia/commons/thumb/7/75/Charlemagne_denier_Mayence_812_814.jpg/600px-Charlemagne_denier_Mayence_812_814.jpg",
            "saladin": "https://upload.wikimedia.org/wikipedia/commons/thumb/3/3d/Saladin_the_Victorious.jpg/600px-Saladin_the_Victorious.jpg",
            "marco_polo": "https://upload.wikimedia.org/wikipedia/commons/thumb/8/8b/Marco_Polo_portrait.jpg/600px-Marco_Polo_portrait.jpg",
            
            # Renaissance & Early Modern
            # Leonardo - Public Renaissance portrait
            "leonardo_da_vinci": "https://upload.wikimedia.org/wikipedia/commons/thumb/c/cb/Francesco_Melzi_-_Portrait_of_Leonardo.jpg/600px-Francesco_Melzi_-_Portrait_of_Leonardo.jpg",
            "napoleon": "https://upload.wikimedia.org/wikipedia/commons/thumb/5/50/Jacques-Louis_David_-_The_Emperor_Napoleon_in_His_Study_at_the_Tuileries_-_Google_Art_Project.jpg/600px-Jacques-Louis_David_-_The_Emperor_Napoleon_in_His_Study_at_the_Tuileries_-_Google_Art_Project.jpg",
            
            # Russian History
            "rurik": "https://upload.wikimedia.org/wikipedia/commons/thumb/3/33/Rurik.jpg/600px-Rurik.jpg",
            "alexander_nevsky": "https://upload.wikimedia.org/wikipedia/commons/thumb/8/8b/Alexander_Nevsky_by_Korzhev-Chuvelyov.jpg/600px-Alexander_Nevsky_by_Korzhev-Chuvelyov.jpg", 
            "dmitry": "https://upload.wikimedia.org/wikipedia/commons/thumb/4/49/Dmitry_Donskoy_by_Vasily_Vereshchagin.jpg/600px-Dmitry_Donskoy_by_Vasily_Vereshchagin.jpg",
            "ivan_terrible": "https://upload.wikimedia.org/wikipedia/commons/thumb/f/f8/Ivan_the_Terrible_%281530-1584%29.PNG/600px-Ivan_the_Terrible_%281530-1584%29.PNG",
            "peter_the_great": "https://upload.wikimedia.org/wikipedia/commons/thumb/7/72/Peter_der-Grosse_1838.jpg/600px-Peter_der-Grosse_1838.jpg"
        }
        
        # Use public URL or fallback to a reliable front-facing portrait
        full_image_url = public_avatar_urls.get(avatar_id, public_avatar_urls["herodotus"])
        
        # Select appropriate voice based on avatar
        voice_mapping = {
            # Wise/Scholarly
            "herodotus": "en-US-AriaNeural",
            "confucius": "en-US-DavisNeural",
            "leonardo_da_vinci": "en-US-AndrewNeural",
            "pericles": "en-US-DavisNeural",
            
            # Royal/Imperial - Female
            "cleopatra": "en-US-JennyNeural",
            "nefertiti": "en-US-AriaNeural",
            
            # Royal/Imperial - Male
            "pharaoh_ramesses": "en-US-BrandonNeural", 
            "caesar_augustus": "en-US-EricNeural",
            "charlemagne": "en-US-GuyNeural",
            "napoleon": "en-US-BrianNeural",
            
            # Warriors/Leaders
            "alexander_great": "en-US-BrianNeural",
            "saladin": "en-US-TonyNeural",
            "alexander_nevsky": "en-US-JasonNeural",
            "dmitry": "en-US-DavisNeural",
            "ivan_terrible": "en-US-TonyNeural",
            "peter_the_great": "en-US-EricNeural",
            
            # Adventurers
            "marco_polo": "en-US-AndrewNeural",
            "rurik": "en-US-JasonNeural"
        }
        
        voice = voice_mapping.get(avatar_id, "en-US-AriaNeural")
        
        # Create the talking video
        result = self.create_talking_video(
            image_url=full_image_url,
            text=speech_text,
            voice=voice
        )
        
        if not result.get("success"):
            # Return fallback for failed generation
            result["fallback_video"] = "/static/videos/default_lesson.mp4"
        
        return result