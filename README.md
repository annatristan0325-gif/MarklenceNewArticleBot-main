# 🤖 Marklence AI Research & Competitor Intelligence Bot

An automated Python bot that collects AI news and competitor updates, summarizes them using GPT-4, and distributes daily intelligence reports via email, Discord, and website API.

---

## ✨ Features

- 🧠 **AI News Aggregation** - Automatically fetches the latest AI and machine learning news
- 🏢 **Competitor Monitoring** - Tracks updates from major AI companies (OpenAI, Anthropic, DeepMind, Meta AI, Mistral AI, xAI)
- 🤖 **GPT-4 Summarization** - Intelligent summarization of articles for business audiences
- 📧 **Email Reports** - Sends formatted daily reports via SMTP (Gmail supported)
- 💬 **Discord Integration** - Posts reports to Discord channels via webhooks
- 🌐 **Website API Integration** - Publishes reports to your website via REST API
- ⏰ **Automated Scheduling** - Runs daily at 8:00 AM (configurable)

---

## 📋 Prerequisites

- Python 3.10 or higher
- API keys for:
  - OpenAI (GPT-4 access)
  - NewsAPI
  - Gmail App Password (for email)
  - Discord Webhook URL
  - Your website API (optional)

---

## 🚀 Installation

### 1. Clone the Repository
```bash
git clone <repository-url>
cd MarklenceNewArticleBot
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

Or if using a virtual environment (recommended):
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 3. Configure Environment Variables

Create a `.env` file in the project root:

```env
OPENAI_API_KEY=sk-your-openai-api-key-here
NEWS_API_KEY=your-newsapi-key-here
EMAIL_USER=your-email@gmail.com
EMAIL_PASS=your-gmail-app-password
DISCORD_WEBHOOK_URL=https://discord.com/api/webhooks/your-webhook-url
WEBSITE_API_URL=https://yourwebsite.com/api/post_report
WEBSITE_API_KEY=your-website-api-key
```

> ⚠️ **Important:** Never commit your `.env` file. It's already included in `.gitignore`.

---

## 🔑 API Setup Guide

### OpenAI API Key
1. Visit [OpenAI Platform](https://platform.openai.com/)
2. Sign up or log in
3. Navigate to API Keys section
4. Create a new secret key
5. Copy and paste into `.env`

### NewsAPI Key
1. Visit [NewsAPI.org](https://newsapi.org/)
2. Register for a free account
3. Get your API key from the dashboard
4. Add to `.env` file

### Gmail App Password
1. Enable 2-Step Verification on your Google Account
2. Go to [Google Account Security](https://myaccount.google.com/security)
3. Under "Signing in to Google", select "App passwords"
4. Generate a new app password for "Mail"
5. Use this 16-character password (not your regular Gmail password)

### Discord Webhook
1. Open Discord and navigate to your server
2. Go to **Server Settings** → **Integrations** → **Webhooks**
3. Click **New Webhook**
4. Configure name and channel
5. Click **Copy Webhook URL**
6. Paste into `.env` file

---

## 📁 Project Structure

```
MarklenceNewArticleBot/
├── bot.py              # Main bot script with scheduling logic
├── config.py           # Configuration loader and competitor list
├── requirements.txt    # Python dependencies
├── .env                # Environment variables (create this)
├── .gitignore          # Git ignore rules
└── README.md           # This file
```

---

## 🎯 Usage

### Run the Bot

Start the bot manually:
```bash
python bot.py
```

The bot will:
1. Check for scheduled tasks every 60 seconds
2. Run the main report generation at 8:00 AM daily
3. Continue running until stopped (Ctrl+C)

### Run a One-Time Report

To test the bot immediately, you can modify `bot.py` to call `main()` directly, or use a Python REPL:
```python
from bot import main
main()
```

---

## ⚙️ Configuration

### Customize Competitors

Edit `config.py` to add or remove companies from monitoring:

```python
COMPETITORS = [
    "OpenAI", 
    "Anthropic", 
    "Google DeepMind", 
    "Meta AI", 
    "Mistral AI", 
    "xAI",
    "Your Company Here"  # Add custom entries
]
```

### Change Schedule Time

Edit `bot.py` to modify the schedule:

```python
# Current: 8:00 AM daily
schedule.every().day.at("08:00").do(main)

# Example: 9:30 AM daily
schedule.every().day.at("09:30").do(main)

# Example: Every 12 hours
schedule.every(12).hours.do(main)
```

### Adjust News Count

Modify the `count` parameter in `build_report()` function:

```python
ai_articles = fetch_news("artificial intelligence OR machine learning OR AI startups", count=10)
```

---

## 🔧 Dependencies

- `openai` - OpenAI GPT-4 API client
- `requests` - HTTP library for API calls
- `schedule` - Task scheduling
- `discord-webhook` - Discord webhook integration
- `python-dotenv` - Environment variable management

See `requirements.txt` for complete list.

---

## 🐛 Troubleshooting

### Import Errors
If you see import errors, ensure all dependencies are installed:
```bash
pip install -r requirements.txt
```

### API Key Errors
- Verify all API keys are correct in `.env`
- Check that `.env` file is in the project root
- Ensure no extra spaces in `.env` file values

### Email Not Sending
- Use Gmail App Password, not your regular password
- Ensure 2-Step Verification is enabled
- Check that `EMAIL_USER` matches your Gmail address exactly

### Discord Webhook Not Working
- Verify the webhook URL is correct
- Ensure the webhook hasn't been deleted
- Check that the bot has permission to post in the channel

### Rate Limiting
- NewsAPI free tier has rate limits (100 requests/day)
- OpenAI API has usage-based pricing and rate limits
- Adjust `count` parameter or add delays if needed

---

## 📝 Notes

- The bot truncates Discord messages to 1900 characters (Discord limit is 2000)
- NewsAPI requires a paid plan for some features
- OpenAI API usage incurs costs based on token usage
- The bot runs continuously; use a process manager (PM2, systemd) for production

---

## 🔮 Future Enhancements

- [ ] Add error handling and logging
- [ ] Support for multiple email recipients
- [ ] Database storage for historical reports
- [ ] PDF report generation
- [ ] Slack and Telegram integration
- [ ] Web dashboard for configuration
- [ ] Rate limit handling and retry logic
- [ ] Support for multiple news sources

---

## 📄 License

This project is provided as-is for educational and personal use.

---

## 👤 Author

**Marklence @JoyfulKiwi**  
AI-driven insights & workflow automation

---

## ⚠️ Disclaimer

This bot uses third-party APIs that may have:
- Usage costs (OpenAI)
- Rate limits (NewsAPI)
- Terms of service restrictions

Always monitor API usage and handle credentials securely. Never commit API keys or secrets to version control.
