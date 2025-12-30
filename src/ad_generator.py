import os
import requests
from openai import OpenAI
from datetime import datetime
from .config import config


class AdGenerator:
    """Generates perfume advertisements using OpenAI"""
    
    def __init__(self, api_key=None):
        self.api_key = api_key or config.openai_api_key
        if not self.api_key:
            raise ValueError("OpenAI API key is required")
        
        self.client = OpenAI(api_key=self.api_key)
        self.output_dir = "generated_ads"
        
        if not os.path.exists(self.output_dir):
            os.makedirs(self.output_dir)
    
    def generate_image(self, custom_description=None):
        """
        Generate a perfume ad image using DALL-E
        
        Args:
            custom_description: Optional custom perfume description
            
        Returns:
            str: Path to the generated image file
        """
        print("🎨 Generating perfume ad image...")
        
        prompt = config.get_ad_prompt(custom_description)
        
        try:
            response = self.client.images.generate(
                model="dall-e-3",
                prompt=prompt,
                size=config.image_size,
                quality=config.image_quality,
                n=1
            )
            
            image_url = response.data[0].url
            print(f"✅ Image generated successfully!")
            
            image_path = self._download_image(image_url)
            print(f"💾 Image saved to: {image_path}")
            
            return image_path
            
        except Exception as e:
            print(f"❌ Error generating image: {str(e)}")
            raise
    
    def generate_caption(self, custom_description=None):
        """
        Generate an engaging caption using GPT
        
        Args:
            custom_description: Optional custom perfume description
            
        Returns:
            str: Generated caption with hashtags
        """
        print("✍️  Generating caption...")
        
        prompt = config.get_caption_prompt(custom_description)
        
        try:
            response = self.client.chat.completions.create(
                model="gpt-4",
                messages=[
                    {
                        "role": "system",
                        "content": "You are a professional copywriter specializing in luxury perfume advertisements for social media."
                    },
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],
                temperature=0.8,
                max_tokens=150
            )
            
            caption = response.choices[0].message.content.strip()
            
            hashtags = " ".join(config.default_hashtags)
            full_caption = f"{caption}\n\n{hashtags}"
            
            print(f"✅ Caption generated successfully!")
            print(f"\n📝 Caption:\n{full_caption}\n")
            
            return full_caption
            
        except Exception as e:
            print(f"❌ Error generating caption: {str(e)}")
            raise
    
    def generate_ad(self, custom_description=None):
        """
        Generate a complete ad (image + caption)
        
        Args:
            custom_description: Optional custom perfume description
            
        Returns:
            tuple: (image_path, caption)
        """
        print("🚀 Starting ad generation process...\n")
        
        image_path = self.generate_image(custom_description)
        caption = self.generate_caption(custom_description)
        
        print("✨ Ad generation complete!")
        
        return image_path, caption
    
    def _download_image(self, url):
        """Download image from URL and save to disk"""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"perfume_ad_{timestamp}.png"
        filepath = os.path.join(self.output_dir, filename)
        
        response = requests.get(url)
        response.raise_for_status()
        
        with open(filepath, 'wb') as f:
            f.write(response.content)
        
        return filepath
