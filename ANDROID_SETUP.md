# Android Setup Guide

This guide will help you run the Perfume Ad AI Agent on your Android phone locally.

## 🎯 Quick Start Options

You have three main options to run this on Android:

1. **Streamlit Web App** (Recommended) - Easiest, mobile-friendly UI
2. **Termux Terminal** - Full Python CLI experience
3. **Pydroid 3 IDE** - Python app with built-in editor

---

## Option 1: Streamlit Web App (Recommended)

### Prerequisites
- Android 7.0 or higher
- ~100 MB free storage
- Internet connection

### Step 1: Install Termux

1. Go to [F-Droid](https://f-droid.org/en/packages/com.termux/) or GitHub releases
2. Download and install **Termux** (not Termux:Style or Termux:API)
3. Open Termux and allow storage permissions when prompted

### Step 2: Update Termux Packages

```bash
pkg update && pkg upgrade
pkg install python
```

### Step 3: Install Dependencies

```bash
pip install --upgrade pip
pip install streamlit openai python-dotenv requests Pillow
```

### Step 4: Set Up Your Project

```bash
# Create project directory
mkdir -p ~/perfume-ad-agent
cd ~/perfume-ad-agent

# Copy or create your .env file (see .env.example)
# Transfer streamlit_app.py, main.py, and src/ folder to this directory
```

### Step 5: Run the Streamlit App

```bash
# Allow external access from your phone's browser
streamlit run streamlit_app.py --server.address=0.0.0.0 --server.port=8501
```

### Step 6: Access the App

1. Open your phone's web browser
2. Go to: `http://localhost:8501`
3. You now have a mobile-friendly UI for generating ads!

**Pro Tip**: To access from other devices on your network, use your phone's IP address:
```bash
# Find your phone's IP
ip addr show wlan0 | grep inet

# Then access from browser: http://YOUR_PHONE_IP:8501
```

---

## Option 2: Termux CLI (Terminal Mode)

### Step 1: Install Termux and Python

```bash
pkg update && pkg upgrade
pkg install python
```

### Step 2: Install Project Dependencies

```bash
pip install --upgrade pip
pip install openai python-dotenv requests Pillow
```

### Step 3: Set Up Project Files

```bash
mkdir -p ~/perfume-ad-agent
cd ~/perfume-ad-agent
```

Transfer these files to the directory:
- `main.py`
- `src/` folder (with all Python files)
- `.env` (create from `.env.example`)

### Step 4: Run the App

Generate ad without posting (safe mode):
```bash
python main.py --no-post
```

Generate and post to Instagram:
```bash
python main.py
```

Generate 3 variations:
```bash
python main.py --variations 3 --no-post
```

Verify credentials only:
```bash
python main.py --verify-only
```

---

## Option 3: Pydroid 3 (Python IDE)

### Step 1: Install Pydroid 3

1. Download **Pydroid 3** from Google Play Store
2. Open the app and complete initial setup
3. Grant storage permissions

### Step 2: Install Required Libraries

In Pydroid 3:
1. Click the menu (three dots)
2. Select "Pip"
3. Install these packages one by one:
   ```
   openai
   python-dotenv
   requests
   Pillow
   ```

### Step 3: Import Your Project

1. Connect your phone to computer via USB
2. Copy the entire project folder to your phone's storage
3. In Pydroid 3, open the project folder

### Step 4: Run the App

1. Open `main.py` in Pydroid 3
2. Click the play button ▶️ to run
3. Or use the Pydroid console to run commands

---

## 📱 File Transfer to Android

### Method A: Using USB Cable

1. Connect phone to computer with USB
2. Select "File Transfer" mode on phone
3. Copy project files to phone's internal storage
4. Access files in Termux: `/sdcard/PerfumeAdAgent/`

### Method B: Using Termux (SSH/SFTP)

On your computer:
```bash
# If using SCP (from computer to phone)
scp -r /path/to/project/* your_phone_ip:/data/data/com.termux/files/home/perfume-ad-agent/

# If using SFTP
sftp your_phone_ip
put -r /path/to/project/*
```

### Method C: Using Git

In Termux:
```bash
pkg install git
cd ~/perfume-ad-agent
git clone YOUR_REPO_URL .
```

---

## ⚙️ Configuration

### Set Up Your .env File

Create a `.env` file in your project directory:

```env
# OpenAI API Configuration
OPENAI_API_KEY=your_actual_openai_api_key_here

# Instagram Configuration
INSTAGRAM_ACCESS_TOKEN=your_actual_instagram_token_here
INSTAGRAM_BUSINESS_ACCOUNT_ID=your_business_account_id_here

# Perfume Brand Details
BRAND_NAME=Your Perfume Brand
PERFUME_NAME=Signature Scent
PERFUME_DESCRIPTION=A luxurious fragrance with notes of rose and vanilla
BRAND_STYLE=elegant, modern, luxurious
```

### Get OpenAI API Key

1. Go to [platform.openai.com](https://platform.openai.com/)
2. Sign up or log in
3. Go to API keys section
4. Create a new API key

### Get Instagram Access Token

1. Go to [Facebook Developers](https://developers.facebook.com/)
2. Create an app and add Instagram Graph API
3. Connect your Instagram Business Account
4. Generate a long-lived access token
5. Get your Business Account ID from Graph API Explorer

---

## 🔧 Troubleshooting

### Termux Issues

**"pkg command not found"**
```bash
apt update && apt upgrade
apt install python
```

**"Permission denied" when running Python**
```bash
chmod +x main.py
```

**Storage access denied**
```bash
termux-setup-storage
```

### Streamlit Issues

**Can't access from browser**
```bash
# Try explicitly setting the address
streamlit run streamlit_app.py --server.address=127.0.0.1 --server.port=8501
```

**Import errors**
```bash
# Install dependencies in the same directory
pip install -r requirements.txt
```

### Performance Tips

**Streamlit running slow?**
- Reduce image size in config
- Close other apps
- Clear Termux cache: `termux-setup-storage` then `pkg clean`

**Memory errors?**
- Restart Termux completely
- Clear app cache in Android settings
- Run fewer variations at once

---

## 🎨 Mobile UI Tips

The Streamlit app is optimized for mobile:

- **Portrait mode**: All controls accessible with one hand
- **Large buttons**: Easy to tap on small screens
- **Responsive layout**: Adapts to different screen sizes
- **Dark mode**: Streamlit automatically follows system theme
- **Touch-friendly**: All inputs designed for touch interaction

---

## 🔒 Security Considerations

1. **Never commit `.env` file** - It contains sensitive API keys
2. **Use strong access tokens** - Generate long-lived Instagram tokens
3. **Monitor API usage** - Check your OpenAI and Facebook dashboards
4. **Review generated content** - Use safe mode before posting
5. **Secure your phone** - Use lock screen and encryption

---

## 📚 Additional Resources

- [Streamlit Documentation](https://docs.streamlit.io/)
- [Termux Wiki](https://wiki.termux.com/)
- [OpenAI API Reference](https://platform.openai.com/docs)
- [Instagram Graph API](https://developers.facebook.com/docs/instagram-api)

---

## 💡 Pro Tips for Android Users

1. **Save frequently used commands** in a shell script:
   ```bash
   echo "streamlit run streamlit_app.py --server.address=0.0.0.0" > ~/start.sh
   chmod +x ~/start.sh
   ~/start.sh
   ```

2. **Use Termux:Widget** to add home screen shortcuts for quick access

3. **Set up SSH access** to work from your computer:
   ```bash
   pkg install openssh
   sshd
   # Then SSH from your computer
   ```

4. **Enable auto-start** (requires Termux:Boot) to run background processes

5. **Use Termux:API** to integrate with Android features (notifications, etc.)

---

## 🆘 Need Help?

If you encounter issues:

1. Check the main [README.md](README.md) for general troubleshooting
2. Review [SETUP_GUIDE.md](SETUP_GUIDE.md) for detailed setup instructions
3. Open an issue on GitHub with:
   - Android version
   - Method used (Termux/Pydroid)
   - Error message or screenshot
   - Steps to reproduce

---

**Enjoy creating beautiful perfume ads on the go! 🌸**
