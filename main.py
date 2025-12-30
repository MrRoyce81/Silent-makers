#!/usr/bin/env python3
"""
Perfume Ad AI Agent
Main entry point for generating and posting perfume advertisements
"""

import sys
import argparse
from src.config import config
from src.ad_generator import AdGenerator
from src.instagram_poster import InstagramPoster


def print_banner():
    """Print a nice banner"""
    banner = """
    ╔═══════════════════════════════════════╗
    ║   🌸 Perfume Ad AI Agent 🌸          ║
    ║   Automated Ad Generation & Posting   ║
    ╚═══════════════════════════════════════╝
    """
    print(banner)


def validate_config():
    """Validate configuration and return errors if any"""
    errors = config.validate()
    
    if errors:
        print("❌ Configuration errors found:\n")
        for error in errors:
            print(f"   • {error}")
        print("\n💡 Please check your .env file and ensure all required variables are set.")
        print("   See .env.example for reference.\n")
        return False
    
    return True


def main():
    """Main execution function"""
    parser = argparse.ArgumentParser(
        description="Generate and post perfume advertisements to Instagram"
    )
    
    parser.add_argument(
        "--perfume-name",
        type=str,
        help="Custom perfume name (overrides .env)"
    )
    
    parser.add_argument(
        "--description",
        type=str,
        help="Custom perfume description (overrides .env)"
    )
    
    parser.add_argument(
        "--no-post",
        action="store_true",
        help="Generate ad but don't post to Instagram"
    )
    
    parser.add_argument(
        "--verify-only",
        action="store_true",
        help="Only verify Instagram credentials without generating/posting"
    )
    
    parser.add_argument(
        "--variations",
        type=int,
        default=1,
        help="Number of ad variations to generate (default: 1)"
    )
    
    args = parser.parse_args()
    
    print_banner()
    
    if not validate_config():
        sys.exit(1)
    
    if args.perfume_name:
        config.perfume_name = args.perfume_name
        print(f"📝 Using custom perfume name: {args.perfume_name}")
    
    custom_description = args.description
    
    try:
        if args.verify_only:
            print("🔍 Verifying Instagram credentials...\n")
            poster = InstagramPoster()
            if poster.verify_credentials():
                print("\n✅ All credentials are valid!")
                sys.exit(0)
            else:
                print("\n❌ Credential verification failed!")
                sys.exit(1)
        
        generator = AdGenerator()
        
        if args.variations > 1:
            print(f"🎲 Generating {args.variations} variations...\n")
        
        results = []
        
        for i in range(args.variations):
            if args.variations > 1:
                print(f"\n{'='*50}")
                print(f"Variation {i + 1} of {args.variations}")
                print(f"{'='*50}\n")
            
            image_path, caption = generator.generate_ad(custom_description)
            
            result = {
                "variation": i + 1,
                "image_path": image_path,
                "caption": caption
            }
            
            if not args.no_post:
                print()
                poster = InstagramPoster()
                
                post_result = poster.post_ad(image_path, caption)
                result.update(post_result)
            else:
                print("⏭️  Skipping Instagram posting (--no-post flag set)")
                result["posted"] = False
            
            results.append(result)
            
            if args.variations > 1 and i < args.variations - 1:
                print("\n⏳ Waiting before generating next variation...")
                import time
                time.sleep(5)
        
        print("\n" + "="*50)
        print("📊 SUMMARY")
        print("="*50)
        
        for result in results:
            if args.variations > 1:
                print(f"\nVariation {result['variation']}:")
            print(f"  📁 Image: {result['image_path']}")
            if result.get('posted') is not False:
                if result.get('success'):
                    print(f"  ✅ Posted: Yes")
                    print(f"  🆔 Post ID: {result.get('post_id')}")
                else:
                    print(f"  ❌ Posted: Failed")
            else:
                print(f"  ⏭️  Posted: Skipped")
        
        print("\n✨ All done! Your perfume ad(s) are ready!")
        
    except KeyboardInterrupt:
        print("\n\n⚠️  Process interrupted by user")
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ Error: {str(e)}")
        sys.exit(1)


if __name__ == "__main__":
    main()
