import os
from dotenv import load_dotenv

load_dotenv()


class Config:
    """Configuration management for the perfume ad AI agent"""
    
    def __init__(self):
        self.openai_api_key = os.getenv("OPENAI_API_KEY")
        self.instagram_access_token = os.getenv("INSTAGRAM_ACCESS_TOKEN")
        self.instagram_business_account_id = os.getenv("INSTAGRAM_BUSINESS_ACCOUNT_ID")
        
        self.brand_name = os.getenv("BRAND_NAME", "Luxe Parfum")
        self.perfume_name = os.getenv("PERFUME_NAME", "Signature Scent")
        self.perfume_description = os.getenv(
            "PERFUME_DESCRIPTION", 
            "A sophisticated blend of floral and woody notes"
        )
        self.brand_style = os.getenv("BRAND_STYLE", "elegant, luxurious, modern")
        
        self.image_size = "1024x1024"
        self.image_quality = "standard"
        
        self.default_hashtags = [
            "#perfume",
            "#fragrance",
            "#luxury",
            "#scent",
            "#perfumelover",
            "#fragranceaddict",
            "#luxuryperfume",
            "#perfumecollection",
            "#scentoftheday",
            "#fragranceoftheday"
        ]
    
    def validate(self):
        """Validate that required configuration is present"""
        errors = []
        
        if not self.openai_api_key:
            errors.append("OPENAI_API_KEY is required")
        
        if not self.instagram_access_token:
            errors.append("INSTAGRAM_ACCESS_TOKEN is required")
        
        if not self.instagram_business_account_id:
            errors.append("INSTAGRAM_BUSINESS_ACCOUNT_ID is required")
        
        return errors
    
    def get_ad_prompt(self, custom_description=None):
        """Generate a prompt for ad image generation"""
        description = custom_description or self.perfume_description
        
        prompt = f"""Create a luxurious perfume advertisement for '{self.perfume_name}' by {self.brand_name}.
Style: {self.brand_style}
Description: {description}

The image should be:
- Professional and high-quality
- Suitable for Instagram
- Featuring an elegant perfume bottle
- With a sophisticated background
- Studio lighting
- Product photography style
- Clean and minimal composition
- Luxury brand aesthetic"""
        
        return prompt
    
    def get_caption_prompt(self, custom_description=None):
        """Generate a prompt for caption generation"""
        description = custom_description or self.perfume_description
        
        prompt = f"""Write an engaging Instagram caption for a perfume advertisement.

Brand: {self.brand_name}
Perfume: {self.perfume_name}
Description: {description}
Style: {self.brand_style}

The caption should be:
- Engaging and captivating
- 2-3 sentences
- Include emotional appeal
- Professional but approachable
- Suitable for Instagram
- No hashtags (they will be added separately)

Write only the caption text, nothing else."""
        
        return prompt


config = Config()
