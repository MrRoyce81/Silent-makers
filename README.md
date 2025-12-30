# Perfume Ad AI Agent

An automated AI agent that generates beautiful perfume advertisements and posts them directly to Instagram.

## Features

- 🎨 AI-generated perfume ad images using DALL-E
- ✍️ AI-generated engaging captions
- 📱 Automatic posting to Instagram
- ⚙️ Configurable perfume details and brand information
- 🔄 Customizable posting schedule
- 🌐 Mobile-friendly web interface (Streamlit)
- 📲 Run locally on Android devices

## Prerequisites

- Python 3.8+
- OpenAI API key (for ad generation)
- Instagram Business Account
- Facebook Developer Account with Instagram Graph API access

## Setup

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Configure Environment Variables

Create a `.env` file in the project root:

```env
# OpenAI API Configuration
OPENAI_API_KEY=your_openai_api_key_here

# Instagram Configuration
INSTAGRAM_ACCESS_TOKEN=your_instagram_access_token_here
INSTAGRAM_BUSINESS_ACCOUNT_ID=your_business_account_id_here

# Perfume Brand Details
BRAND_NAME=Your Perfume Brand
PERFUME_NAME=Your Perfume Name
PERFUME_DESCRIPTION=A luxurious fragrance with notes of...
BRAND_STYLE=elegant, modern, luxurious
```

### 3. Instagram API Setup

To get your Instagram access token and business account ID:

1. Go to [Facebook Developers](https://developers.facebook.com/)
2. Create a new app or use an existing one
3. Add "Instagram Graph API" product
4. Connect your Instagram Business Account
5. Generate a long-lived access token
6. Get your Instagram Business Account ID from the Graph API Explorer

See [Instagram API Documentation](https://developers.facebook.com/docs/instagram-api) for detailed instructions.

## Usage

### Generate and Post an Ad

```bash
python main.py
```

### Generate Ad Only (No Posting)

```bash
python main.py --no-post
```

### Custom Perfume Details

```bash
python main.py --perfume-name "Rose Elegance" --description "A romantic blend of roses and vanilla"
```

### Generate Multiple Variations

```bash
python main.py --variations 3
```

### Run Web Interface (Mobile-Friendly)

```bash
streamlit run streamlit_app.py
```

### Android Setup

Want to run this on your Android phone? See [ANDROID_SETUP.md](ANDROID_SETUP.md) for detailed instructions on:

- Running via Termux (CLI)
- Running via Streamlit web app (Recommended)
- Running via Pydroid 3 IDE

Quick start for Android:
```bash
# In Termux
pkg install python
pip install -r requirements.txt
streamlit run streamlit_app.py --server.address=0.0.0.0
# Then open http://localhost:8501 in your browser
```

## Project Structure

```
.
├── main.py                 # Main CLI entry point
├── streamlit_app.py        # Web interface (mobile-friendly)
├── src/
│   ├── __init__.py
│   ├── ad_generator.py     # AI ad generation logic
│   ├── instagram_poster.py # Instagram API integration
│   └── config.py           # Configuration management
├── requirements.txt        # Python dependencies
├── .env.example           # Example environment variables
├── .gitignore
├── README.md              # Main documentation
└── ANDROID_SETUP.md       # Android setup instructions
```

## Configuration Options

You can customize the ad generation in `src/config.py`:

- **Image Style**: Change the visual style of generated ads
- **Caption Style**: Adjust tone and style of captions
- **Image Size**: Set output image dimensions
- **Hashtags**: Configure relevant hashtags

## Examples

The agent can generate various styles of perfume ads:

- Luxury/Elegant style
- Modern/Minimalist style
- Vintage/Classic style
- Bold/Colorful style

## Safety and Best Practices

- Never commit your `.env` file or API keys to version control
- Use long-lived Instagram tokens and implement token refresh logic
- Monitor your API usage to stay within rate limits
- Review generated content before posting (use `--no-post` flag)
- Comply with Instagram's posting guidelines and API terms

## Troubleshooting

### "Invalid Instagram Access Token"
- Ensure your token is a long-lived token
- Check if the token has expired and generate a new one
- Verify your app has the necessary permissions

### "OpenAI API Error"
- Check your API key is valid and has credits
- Ensure you have access to DALL-E API

### "Image Upload Failed"
- Check image format (Instagram accepts JPG, PNG)
- Ensure image meets Instagram's size requirements
- Verify your Instagram account is a Business Account

## License

MIT License

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.
