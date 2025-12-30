#!/usr/bin/env python3
"""
Example usage of the Perfume Ad AI Agent as a library
"""

from src.ad_generator import AdGenerator
from src.instagram_poster import InstagramPoster
from src.config import config


def example_1_basic_usage():
    """Basic usage: Generate and post an ad"""
    print("Example 1: Basic Usage\n")
    
    generator = AdGenerator()
    image_path, caption = generator.generate_ad()
    
    poster = InstagramPoster()
    result = poster.post_ad(image_path, caption)
    
    print(f"Posted successfully! Post ID: {result['post_id']}")


def example_2_custom_description():
    """Generate ad with custom description"""
    print("Example 2: Custom Description\n")
    
    custom_desc = "A vibrant summer fragrance with citrus notes and sea breeze"
    
    generator = AdGenerator()
    image_path, caption = generator.generate_ad(custom_description=custom_desc)
    
    print(f"Image saved to: {image_path}")
    print(f"Caption: {caption}")


def example_3_generate_without_posting():
    """Generate ad content without posting"""
    print("Example 3: Generate Without Posting\n")
    
    generator = AdGenerator()
    
    image_path = generator.generate_image()
    caption = generator.generate_caption()
    
    print("Ad generated but not posted")
    print(f"Review the image at: {image_path}")


def example_4_verify_instagram():
    """Verify Instagram credentials"""
    print("Example 4: Verify Instagram Credentials\n")
    
    poster = InstagramPoster()
    
    if poster.verify_credentials():
        print("✅ Instagram credentials are valid!")
    else:
        print("❌ Invalid credentials")


def example_5_get_post_info():
    """Get information about a posted ad"""
    print("Example 5: Get Post Information\n")
    
    post_id = "YOUR_POST_ID_HERE"
    
    poster = InstagramPoster()
    info = poster.get_post_info(post_id)
    
    print(f"Post URL: {info['permalink']}")
    print(f"Posted at: {info['timestamp']}")


def example_6_multiple_variations():
    """Generate multiple ad variations"""
    print("Example 6: Multiple Variations\n")
    
    generator = AdGenerator()
    
    descriptions = [
        "Fresh and floral with rose and jasmine",
        "Bold and mysterious with oud and leather",
        "Light and airy with vanilla and musk"
    ]
    
    for i, desc in enumerate(descriptions, 1):
        print(f"\nGenerating variation {i}...")
        image_path, caption = generator.generate_ad(custom_description=desc)
        print(f"Variation {i} complete!")


if __name__ == "__main__":
    print("=" * 60)
    print("Perfume Ad AI Agent - Example Usage")
    print("=" * 60)
    print()
    
    print("Choose an example to run:")
    print("1. Basic Usage (Generate & Post)")
    print("2. Custom Description")
    print("3. Generate Without Posting")
    print("4. Verify Instagram Credentials")
    print("5. Get Post Information")
    print("6. Multiple Variations")
    print()
    
    choice = input("Enter example number (1-6): ").strip()
    print()
    
    examples = {
        "1": example_1_basic_usage,
        "2": example_2_custom_description,
        "3": example_3_generate_without_posting,
        "4": example_4_verify_instagram,
        "5": example_5_get_post_info,
        "6": example_6_multiple_variations
    }
    
    if choice in examples:
        try:
            examples[choice]()
        except Exception as e:
            print(f"Error: {e}")
    else:
        print("Invalid choice")
