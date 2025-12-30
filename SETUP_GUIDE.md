# Setup Guide - Perfume Ad AI Agent

This guide will walk you through setting up the Perfume Ad AI Agent from scratch.

## Step 1: Install Python Dependencies

```bash
pip install -r requirements.txt
```

Or if you're using a virtual environment (recommended):

```bash
# Create virtual environment
python3 -m venv venv

# Activate it
source venv/bin/activate  # On Linux/Mac
# or
venv\Scripts\activate  # On Windows

# Install dependencies
pip install -r requirements.txt
```

## Step 2: Get OpenAI API Key

1. Go to [OpenAI Platform](https://platform.openai.com/)
2. Sign up or log in to your account
3. Navigate to API Keys section
4. Click "Create new secret key"
5. Copy the key (it starts with `sk-proj-...`)
6. **Important**: Make sure you have credits on your account

### Required OpenAI Access
- **DALL-E 3**: For image generation
- **GPT-4**: For caption generation (can fallback to GPT-3.5-turbo if needed)

## Step 3: Set Up Instagram Business Account

### Prerequisites
- You need an **Instagram Business Account** (not a personal account)
- The account must be connected to a Facebook Page

### Convert to Business Account
1. Open Instagram app
2. Go to Settings → Account
3. Switch to Professional Account
4. Choose "Business"
5. Connect to a Facebook Page (create one if needed)

## Step 4: Set Up Facebook Developer Account & App

### Create Facebook App
1. Go to [Facebook Developers](https://developers.facebook.com/)
2. Click "My Apps" → "Create App"
3. Choose "Business" as app type
4. Fill in app details (name, contact email)
5. Click "Create App"

### Add Instagram Graph API
1. In your app dashboard, click "Add Product"
2. Find "Instagram Graph API" and click "Set Up"
3. You'll be redirected to the Instagram API documentation

### Get Access Token

#### Option A: Using Graph API Explorer (Quick Test)
1. Go to [Graph API Explorer](https://developers.facebook.com/tools/explorer/)
2. Select your app from dropdown
3. Click "Generate Access Token"
4. Add permissions: `instagram_basic`, `instagram_content_publish`
5. Copy the token

**Note**: This token expires in 1-2 hours. For production, use Option B.

#### Option B: Long-Lived Token (Recommended)
1. Get a short-lived token from Graph API Explorer
2. Exchange it for a long-lived token (60 days) using:

```bash
curl -i -X GET "https://graph.facebook.com/v18.0/oauth/access_token?grant_type=fb_exchange_token&client_id=YOUR_APP_ID&client_secret=YOUR_APP_SECRET&fb_exchange_token=SHORT_LIVED_TOKEN"
```

3. The response will contain a long-lived token

### Get Instagram Business Account ID

Once you have an access token:

```bash
# Get your Facebook Page ID
curl -i -X GET "https://graph.facebook.com/v18.0/me/accounts?access_token=YOUR_ACCESS_TOKEN"

# Get Instagram Business Account ID using Page ID
curl -i -X GET "https://graph.facebook.com/v18.0/PAGE_ID?fields=instagram_business_account&access_token=YOUR_ACCESS_TOKEN"
```

The Instagram Business Account ID will be in the response.

## Step 5: Configure Environment Variables

1. Copy the example environment file:
```bash
cp .env.example .env
```

2. Edit `.env` with your credentials:
```bash
nano .env  # or use any text editor
```

3. Fill in all the required values:
```env
OPENAI_API_KEY=sk-proj-YOUR_KEY_HERE
INSTAGRAM_ACCESS_TOKEN=YOUR_TOKEN_HERE
INSTAGRAM_BUSINESS_ACCOUNT_ID=YOUR_ACCOUNT_ID_HERE
BRAND_NAME=Your Brand Name
PERFUME_NAME=Your Perfume Name
PERFUME_DESCRIPTION=Your perfume description here
BRAND_STYLE=elegant, luxurious, modern
```

## Step 6: Verify Setup

Run the verification command to ensure everything is configured correctly:

```bash
python main.py --verify-only
```

If successful, you should see:
```
✅ Connected to Instagram account: @your_username
✅ All credentials are valid!
```

## Step 7: Generate Your First Ad (Test Mode)

Test the ad generation without posting:

```bash
python main.py --no-post
```

This will:
- Generate an AI image
- Create a caption
- Save the image locally
- NOT post to Instagram

Review the generated content in the `generated_ads/` folder.

## Step 8: Post to Instagram

Once you're happy with the test results, run without the `--no-post` flag:

```bash
python main.py
```

This will generate and automatically post the ad to your Instagram account!

## Troubleshooting

### "Invalid Instagram Access Token"
- Token might be expired (short-lived tokens expire quickly)
- Generate a new long-lived token
- Ensure your app has the correct permissions

### "OpenAI API Error: Insufficient credits"
- Add credits to your OpenAI account at [OpenAI Billing](https://platform.openai.com/account/billing)

### "Instagram account is not a Business account"
- Follow Step 3 to convert your account to Business
- Make sure it's connected to a Facebook Page

### "Permission denied: instagram_content_publish"
- In Facebook App settings, request Instagram permissions
- May need to submit for App Review for some permissions
- For testing, use your own account (doesn't require review)

### Image upload fails
- Ensure image is JPG or PNG format
- Check image size (Instagram requires reasonable sizes)
- Verify your internet connection

## Advanced Configuration

### Customize Ad Style

Edit `src/config.py` to modify:
- Image generation prompts
- Caption style and tone
- Default hashtags
- Image quality and size

### Schedule Automatic Posts

Use cron (Linux/Mac) or Task Scheduler (Windows) to run automatically:

```bash
# Example cron job (daily at 10 AM)
0 10 * * * cd /path/to/project && /path/to/venv/bin/python main.py
```

### Multiple Brand Support

Create multiple `.env` files for different brands:
```bash
.env.brand1
.env.brand2
```

Then specify which to use:
```bash
python main.py --env-file .env.brand1
```

## Rate Limits

Be aware of API rate limits:
- **Instagram**: ~25 posts per day per account
- **OpenAI**: Depends on your plan (check [OpenAI Rate Limits](https://platform.openai.com/account/rate-limits))

## Security Best Practices

1. ✅ Never commit `.env` file to git
2. ✅ Use long-lived tokens and rotate regularly
3. ✅ Keep API keys secret
4. ✅ Use environment variables for sensitive data
5. ✅ Review generated content before posting
6. ✅ Monitor API usage and costs

## Getting Help

- **OpenAI Issues**: [OpenAI Help Center](https://help.openai.com/)
- **Instagram API**: [Instagram Graph API Documentation](https://developers.facebook.com/docs/instagram-api)
- **Facebook Developer Support**: [Facebook Developer Community](https://developers.facebook.com/community/)

## Next Steps

- Customize your brand settings in `.env`
- Experiment with different perfume descriptions
- Generate multiple variations with `--variations 3`
- Set up automated posting schedule
- Monitor engagement on your posts

Happy posting! 🌸✨
