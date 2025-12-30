# API Reference

Complete reference for using the Perfume Ad AI Agent as a library in your own code.

## Installation

```python
from src.ad_generator import AdGenerator
from src.instagram_poster import InstagramPoster
from src.config import config, Config
```

---

## Configuration

### `Config` Class

Manages all configuration settings.

#### Attributes

```python
config.openai_api_key          # OpenAI API key
config.instagram_access_token   # Instagram access token
config.instagram_business_account_id  # Instagram Business Account ID
config.brand_name              # Your brand name
config.perfume_name            # Perfume name
config.perfume_description     # Perfume description
config.brand_style             # Brand style keywords
config.image_size              # Image size (default: "1024x1024")
config.image_quality           # Image quality (default: "standard")
config.default_hashtags        # List of default hashtags
```

#### Methods

##### `validate()`
Validates configuration and returns list of errors.

```python
errors = config.validate()
if errors:
    print("Configuration errors:", errors)
```

**Returns**: `list` - List of error messages (empty if valid)

##### `get_ad_prompt(custom_description=None)`
Generates a prompt for image generation.

```python
prompt = config.get_ad_prompt()
custom_prompt = config.get_ad_prompt("Fresh summer scent")
```

**Parameters**:
- `custom_description` (str, optional): Custom perfume description

**Returns**: `str` - Generated prompt for DALL-E

##### `get_caption_prompt(custom_description=None)`
Generates a prompt for caption generation.

```python
prompt = config.get_caption_prompt()
```

**Parameters**:
- `custom_description` (str, optional): Custom perfume description

**Returns**: `str` - Generated prompt for GPT

---

## Ad Generator

### `AdGenerator` Class

Generates perfume advertisements using OpenAI.

#### Constructor

```python
generator = AdGenerator(api_key=None)
```

**Parameters**:
- `api_key` (str, optional): OpenAI API key. If not provided, uses `config.openai_api_key`

**Raises**: `ValueError` if no API key is provided

#### Methods

##### `generate_image(custom_description=None)`
Generates a perfume ad image using DALL-E 3.

```python
image_path = generator.generate_image()
custom_image = generator.generate_image("Elegant rose fragrance")
```

**Parameters**:
- `custom_description` (str, optional): Custom perfume description

**Returns**: `str` - Path to the generated image file

**Raises**: `Exception` on API errors

**Side Effects**: 
- Creates `generated_ads/` directory if it doesn't exist
- Downloads and saves image to `generated_ads/perfume_ad_TIMESTAMP.png`

##### `generate_caption(custom_description=None)`
Generates an engaging caption using GPT-4.

```python
caption = generator.generate_caption()
custom_caption = generator.generate_caption("Bold leather scent")
```

**Parameters**:
- `custom_description` (str, optional): Custom perfume description

**Returns**: `str` - Generated caption with hashtags

**Raises**: `Exception` on API errors

##### `generate_ad(custom_description=None)`
Generates a complete ad (image + caption).

```python
image_path, caption = generator.generate_ad()
image_path, caption = generator.generate_ad("Refreshing citrus notes")
```

**Parameters**:
- `custom_description` (str, optional): Custom perfume description

**Returns**: `tuple(str, str)` - (image_path, caption)

**Raises**: `Exception` on API errors

---

## Instagram Poster

### `InstagramPoster` Class

Posts content to Instagram using the Graph API.

#### Constructor

```python
poster = InstagramPoster(access_token=None, business_account_id=None)
```

**Parameters**:
- `access_token` (str, optional): Instagram access token. If not provided, uses `config.instagram_access_token`
- `business_account_id` (str, optional): Instagram Business Account ID. If not provided, uses `config.instagram_business_account_id`

**Raises**: `ValueError` if required credentials are not provided

#### Methods

##### `post_ad(image_path, caption)`
Posts an ad to Instagram.

```python
result = poster.post_ad("generated_ads/perfume_ad_123.png", "Check out our new scent! #perfume")
```

**Parameters**:
- `image_path` (str): Path to the image file
- `caption` (str): Caption text with hashtags

**Returns**: `dict` with keys:
- `success` (bool): Whether the post was successful
- `post_id` (str): Instagram post ID
- `container_id` (str): Media container ID

**Raises**: `Exception` on API errors

**Process**:
1. Creates a media container (uploads image)
2. Publishes the media container

##### `get_post_info(post_id)`
Gets information about a published post.

```python
info = poster.get_post_info("123456789")
print(f"Post URL: {info['permalink']}")
print(f"Posted at: {info['timestamp']}")
```

**Parameters**:
- `post_id` (str): Instagram post ID

**Returns**: `dict` with keys:
- `id` (str): Post ID
- `caption` (str): Post caption
- `media_type` (str): Media type (IMAGE, VIDEO, etc.)
- `media_url` (str): URL to the media
- `permalink` (str): Instagram permalink
- `timestamp` (str): ISO 8601 timestamp

**Raises**: `Exception` on API errors

##### `verify_credentials()`
Verifies that Instagram credentials are valid.

```python
if poster.verify_credentials():
    print("Credentials are valid!")
```

**Returns**: `bool` - True if credentials are valid, False otherwise

**Side Effects**: Prints verification status to console

---

## Complete Example

```python
#!/usr/bin/env python3

from src.ad_generator import AdGenerator
from src.instagram_poster import InstagramPoster
from src.config import config

# Validate configuration
errors = config.validate()
if errors:
    print("Configuration errors:", errors)
    exit(1)

# Customize perfume details
config.perfume_name = "Ocean Breeze"
perfume_description = "A fresh aquatic fragrance with hints of sea salt and citrus"

# Generate ad
print("Generating ad...")
generator = AdGenerator()
image_path, caption = generator.generate_ad(perfume_description)

print(f"\nImage saved to: {image_path}")
print(f"Caption: {caption}\n")

# Verify Instagram credentials
print("Verifying Instagram credentials...")
poster = InstagramPoster()
if not poster.verify_credentials():
    print("Invalid Instagram credentials!")
    exit(1)

# Post to Instagram
print("\nPosting to Instagram...")
result = poster.post_ad(image_path, caption)

if result['success']:
    print(f"✅ Posted successfully!")
    print(f"Post ID: {result['post_id']}")
    
    # Get post info
    info = poster.get_post_info(result['post_id'])
    print(f"Post URL: {info['permalink']}")
else:
    print("❌ Failed to post")
```

---

## Error Handling

All methods may raise exceptions. Always use try-except blocks:

```python
try:
    generator = AdGenerator()
    image_path, caption = generator.generate_ad()
    
    poster = InstagramPoster()
    result = poster.post_ad(image_path, caption)
    
except ValueError as e:
    print(f"Configuration error: {e}")
except Exception as e:
    print(f"Unexpected error: {e}")
```

---

## Rate Limits

### OpenAI
- DALL-E 3: 50 requests per minute (varies by tier)
- GPT-4: Varies by tier (check your account)

### Instagram
- Approximately 25 posts per day per account
- Rate limit headers are included in API responses

---

## Best Practices

1. **Always validate configuration first**
   ```python
   errors = config.validate()
   if errors:
       # Handle errors
   ```

2. **Use try-except for API calls**
   ```python
   try:
       image_path, caption = generator.generate_ad()
   except Exception as e:
       # Handle error
   ```

3. **Verify credentials before posting**
   ```python
   if poster.verify_credentials():
       poster.post_ad(image_path, caption)
   ```

4. **Review content before posting**
   ```python
   # Generate first
   image_path, caption = generator.generate_ad()
   
   # Review manually
   input("Review the ad. Press Enter to post...")
   
   # Then post
   poster.post_ad(image_path, caption)
   ```

5. **Handle rate limits gracefully**
   ```python
   import time
   
   for i in range(5):
       generator.generate_ad()
       time.sleep(10)  # Wait between generations
   ```

---

## Environment Variables

All configuration can be set via environment variables:

| Variable | Required | Description |
|----------|----------|-------------|
| `OPENAI_API_KEY` | Yes | OpenAI API key |
| `INSTAGRAM_ACCESS_TOKEN` | Yes | Instagram access token |
| `INSTAGRAM_BUSINESS_ACCOUNT_ID` | Yes | Instagram Business Account ID |
| `BRAND_NAME` | No | Brand name (default: "Luxe Parfum") |
| `PERFUME_NAME` | No | Perfume name (default: "Signature Scent") |
| `PERFUME_DESCRIPTION` | No | Perfume description |
| `BRAND_STYLE` | No | Brand style keywords |

---

## Type Hints

```python
from typing import Tuple, Dict, List, Optional

def generate_ad(custom_description: Optional[str] = None) -> Tuple[str, str]:
    """Returns (image_path, caption)"""
    pass

def post_ad(image_path: str, caption: str) -> Dict[str, any]:
    """Returns result dictionary"""
    pass

def validate() -> List[str]:
    """Returns list of error messages"""
    pass
```
