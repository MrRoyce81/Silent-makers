#!/usr/bin/env python3
"""
Setup verification script for Perfume Ad AI Agent
Tests configuration and API connectivity
"""

import sys
import os


def print_header(text):
    """Print a formatted header"""
    print(f"\n{'='*60}")
    print(f"  {text}")
    print(f"{'='*60}\n")


def test_imports():
    """Test if all required packages are installed"""
    print("🔍 Testing Python package imports...")
    
    packages = {
        "openai": "openai",
        "dotenv": "python-dotenv",
        "requests": "requests",
        "PIL": "Pillow"
    }
    
    missing = []
    
    for package, pip_name in packages.items():
        try:
            __import__(package)
            print(f"  ✅ {pip_name}")
        except ImportError:
            print(f"  ❌ {pip_name} - NOT INSTALLED")
            missing.append(pip_name)
    
    if missing:
        print(f"\n⚠️  Missing packages: {', '.join(missing)}")
        print(f"Install with: pip install {' '.join(missing)}")
        return False
    
    print("\n✅ All packages installed!")
    return True


def test_env_file():
    """Test if .env file exists and has required variables"""
    print("🔍 Checking .env file...")
    
    if not os.path.exists(".env"):
        print("  ❌ .env file not found!")
        print("\n💡 Create one by copying .env.example:")
        print("     cp .env.example .env")
        return False
    
    print("  ✅ .env file exists")
    
    from dotenv import load_dotenv
    load_dotenv()
    
    required_vars = [
        "OPENAI_API_KEY",
        "INSTAGRAM_ACCESS_TOKEN",
        "INSTAGRAM_BUSINESS_ACCOUNT_ID"
    ]
    
    optional_vars = [
        "BRAND_NAME",
        "PERFUME_NAME",
        "PERFUME_DESCRIPTION",
        "BRAND_STYLE"
    ]
    
    missing = []
    
    print("\n  Required variables:")
    for var in required_vars:
        value = os.getenv(var)
        if value and value.strip():
            masked = value[:10] + "..." if len(value) > 10 else value
            print(f"    ✅ {var}: {masked}")
        else:
            print(f"    ❌ {var}: NOT SET")
            missing.append(var)
    
    print("\n  Optional variables:")
    for var in optional_vars:
        value = os.getenv(var)
        if value and value.strip():
            print(f"    ✅ {var}: {value}")
        else:
            print(f"    ⚠️  {var}: Using default")
    
    if missing:
        print(f"\n⚠️  Missing required variables: {', '.join(missing)}")
        print("   Add them to your .env file")
        return False
    
    print("\n✅ All required environment variables are set!")
    return True


def test_openai():
    """Test OpenAI API connectivity"""
    print("🔍 Testing OpenAI API connection...")
    
    try:
        from openai import OpenAI
        from src.config import config
        
        client = OpenAI(api_key=config.openai_api_key)
        
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[{"role": "user", "content": "Say 'test successful' and nothing else"}],
            max_tokens=10
        )
        
        print("  ✅ OpenAI API connection successful!")
        print(f"     Response: {response.choices[0].message.content}")
        return True
        
    except Exception as e:
        print(f"  ❌ OpenAI API test failed: {str(e)}")
        print("\n💡 Check your OPENAI_API_KEY in .env")
        print("   Make sure you have credits: https://platform.openai.com/account/billing")
        return False


def test_instagram():
    """Test Instagram API connectivity"""
    print("🔍 Testing Instagram API connection...")
    
    try:
        from src.instagram_poster import InstagramPoster
        
        poster = InstagramPoster()
        
        if poster.verify_credentials():
            return True
        else:
            print("\n💡 Check your Instagram credentials in .env")
            print("   See SETUP_GUIDE.md for instructions")
            return False
        
    except Exception as e:
        print(f"  ❌ Instagram API test failed: {str(e)}")
        print("\n💡 Check your INSTAGRAM_ACCESS_TOKEN and INSTAGRAM_BUSINESS_ACCOUNT_ID")
        return False


def test_directories():
    """Test if required directories can be created"""
    print("🔍 Testing directory creation...")
    
    try:
        os.makedirs("generated_ads", exist_ok=True)
        print("  ✅ Can create/access generated_ads directory")
        return True
    except Exception as e:
        print(f"  ❌ Cannot create directories: {str(e)}")
        return False


def main():
    """Run all tests"""
    print_header("🔧 Perfume Ad AI Agent - Setup Verification")
    
    print("This script will verify that your environment is properly configured.\n")
    
    tests = [
        ("Package Installation", test_imports),
        ("Environment Configuration", test_env_file),
        ("Directory Access", test_directories),
        ("OpenAI API", test_openai),
        ("Instagram API", test_instagram),
    ]
    
    results = []
    
    for test_name, test_func in tests:
        print_header(test_name)
        try:
            result = test_func()
            results.append((test_name, result))
        except Exception as e:
            print(f"❌ Test crashed: {str(e)}")
            results.append((test_name, False))
    
    print_header("📊 Test Summary")
    
    all_passed = True
    for test_name, result in results:
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"{status} - {test_name}")
        if not result:
            all_passed = False
    
    print()
    
    if all_passed:
        print("🎉 All tests passed! You're ready to generate ads!")
        print("\nNext steps:")
        print("  1. Review your settings in .env")
        print("  2. Test ad generation: python main.py --no-post")
        print("  3. Post to Instagram: python main.py")
        sys.exit(0)
    else:
        print("⚠️  Some tests failed. Please fix the issues above.")
        print("\nFor help, check:")
        print("  - SETUP_GUIDE.md for detailed instructions")
        print("  - QUICK_START.md for a quick overview")
        sys.exit(1)


if __name__ == "__main__":
    main()
