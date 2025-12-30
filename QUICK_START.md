# Quick Start Guide

Get your Perfume Ad AI Agent running in 5 minutes!

## Prerequisites Checklist

- [ ] Python 3.8 or higher installed
- [ ] OpenAI API account with credits
- [ ] Instagram Business Account
- [ ] Facebook Developer account

## Installation (3 steps)

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Configure Your API Keys

Create a `.env` file:

```bash
cp .env.example .env
```

Edit `.env` and add your keys:
```env
OPENAI_API_KEY=your_openai_key
INSTAGRAM_ACCESS_TOKEN=your_instagram_token
INSTAGRAM_BUSINESS_ACCOUNT_ID=your_account_id
BRAND_NAME=My Perfume Brand
PERFUME_NAME=Signature Scent
PERFUME_DESCRIPTION=A luxurious blend of floral and woody notes
```

### 3. Run!

**Option A: Web Interface (Recommended)**
```bash
streamlit run streamlit_app.py
# Then open http://localhost:8501 in your browser
```

**Option B: Command Line**
```bash
# Test without posting
python main.py --no-post

# Post to Instagram
python main.py
```

**Option C: Android Phone**
```bash
# In Termux app:
pkg install python
pip install -r requirements.txt
streamlit run streamlit_app.py --server.address=0.0.0.0
# Then open http://localhost:8501 in your mobile browser
```

See [ANDROID_SETUP.md](ANDROID_SETUP.md) for detailed Android setup instructions.

## Common Commands

```bash
# Generate without posting (safe to test)
python main.py --no-post

# Verify your Instagram credentials
python main.py --verify-only

# Custom perfume name
python main.py --perfume-name "Rose Elegance"

# Custom description
python main.py --description "A romantic fragrance with rose and vanilla"

# Generate 3 variations
python main.py --variations 3 --no-post

# Full custom post
python main.py --perfume-name "Ocean Breeze" --description "Fresh aquatic scent"
```

## What It Does

1. 🤖 Uses GPT-4 to create an engaging caption
2. 🎨 Uses DALL-E 3 to generate a beautiful product image
3. 📱 Posts directly to your Instagram Business account
4. 💾 Saves all generated content locally

## Troubleshooting

### "OpenAI API key is required"
→ Add `OPENAI_API_KEY` to your `.env` file

### "Instagram access token is required"  
→ Add `INSTAGRAM_ACCESS_TOKEN` to your `.env` file

### "Invalid credentials"
→ Run `python main.py --verify-only` to check your setup

### Need detailed help?
→ Check [SETUP_GUIDE.md](SETUP_GUIDE.md) for step-by-step instructions

## Next Steps

- ✅ Customize your brand details in `.env`
- ✅ Test with `--no-post` first
- ✅ Review generated ads before posting
- ✅ Set up automated scheduling (see SETUP_GUIDE.md)

## Support

Need help? Check out:
- [SETUP_GUIDE.md](SETUP_GUIDE.md) - Detailed setup instructions
- [README.md](README.md) - Full documentation
- [examples/example_usage.py](examples/example_usage.py) - Code examples

---

**Pro Tip**: Always test with `--no-post` first to review the generated content before it goes live!
