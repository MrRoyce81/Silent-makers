# 📱 Android Quick Start

Run the Perfume Ad AI Agent on your Android phone in 5 minutes!

## 🚀 Fastest Setup (Recommended)

### Step 1: Install Termux
1. Go to [F-Droid](https://f-droid.org/en/packages/com.termux/)
2. Download and install **Termux**
3. Open Termux and allow storage permissions

### Step 2: Install Dependencies
```bash
pkg update && pkg upgrade
pkg install python
pip install -r requirements.txt
```

### Step 3: Set Up Project Files
Transfer these files to your phone:
- Copy entire project folder to phone storage
- Or clone the repo in Termux (if you have git)

### Step 4: Configure API Keys
```bash
# Create .env file
cp .env.example .env

# Edit .env with your API keys
nano .env
```
Add your keys:
```
OPENAI_API_KEY=sk-proj-xxxxx
INSTAGRAM_ACCESS_TOKEN=IGQVxxxxx
INSTAGRAM_BUSINESS_ACCOUNT_ID=123456789
```

### Step 5: Run the App!
```bash
streamlit run streamlit_app.py --server.address=0.0.0.0
```

### Step 6: Open in Browser
Open your phone's browser and go to: **http://localhost:8501**

🎉 Done! You now have a beautiful mobile interface for generating perfume ads!

---

## 📋 What You'll Need

- Android phone (7.0 or higher)
- Termux app (from F-Droid)
- OpenAI API key
- Instagram Business Account
- ~100 MB free storage

---

## 🎯 Quick Commands

### Start the Web App
```bash
streamlit run streamlit_app.py --server.address=0.0.0.0
```

### Start CLI Mode
```bash
python main.py --no-post
```

### Generate and Post
```bash
python main.py
```

### Verify Credentials
```bash
python main.py --verify-only
```

---

## 💡 Tips

### Generate Without Posting (Safe Mode)
1. Open the web app
2. Make sure "Post to Instagram" is **unchecked**
3. Generate ads
4. Review the results
5. Enable posting if satisfied

### Multiple Variations
1. Set "Number of Variations" to 3-5
2. Generate to create options
3. Pick the best one
4. Enable posting for your favorite

### Battery Saving
- Generate in batches
- Use Wi-Fi
- Close app when done

---

## 🎨 Features Available on Mobile

✅ AI image generation (DALL-E)
✅ AI caption writing (GPT-4)
✅ Instagram posting
✅ Multiple variations
✅ Safe mode preview
✅ Touch-friendly UI
✅ Portrait mode support
✅ Dark mode

---

## 🔧 Troubleshooting

### Can't access localhost
Try this instead:
```bash
# Find your phone's IP
ip addr show wlan0 | grep inet

# Use your IP address in browser
# Example: http://192.168.1.100:8501
```

### Import errors
```bash
pip install --upgrade -r requirements.txt
```

### Storage permission denied
```bash
termux-setup-storage
```

### Slow performance
- Close other apps
- Reduce number of variations
- Use faster internet connection

---

## 📚 More Information

- **Detailed Setup**: [ANDROID_SETUP.md](ANDROID_SETUP.md)
- **All Features**: [ANDROID_FEATURES.md](ANDROID_FEATURES.md)
- **Main Documentation**: [README.md](README.md)

---

## 🎉 Enjoy Creating Ads Anywhere!

Now you can generate beautiful perfume ads:
- At home
- In transit
- While traveling
- At events
- Anywhere! 🌸✨

**Got questions?** Check [ANDROID_SETUP.md](ANDROID_SETUP.md) for comprehensive documentation.
