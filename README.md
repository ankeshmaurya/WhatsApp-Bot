# 🤖 WhatsApp SmartBot — Python Flask + Meta Cloud API

A full-featured WhatsApp chatbot with a modern web dashboard. Built with **Python Flask** and the official **Meta WhatsApp Cloud API** (free tier available).

## ✨ Features

- 📊 **Real-time Dashboard** — Message statistics, live activity monitoring
- ⚡ **Smart Auto-Reply Rules** — Keyword-based responses with full CRUD management
- ✉️ **Manual Message Sender** — Compose and send messages with live preview
- 📋 **Complete Message Logs** — Full conversation history with filtering
- ⚙️ **Visual Settings Page** — Configure API credentials without editing code
- 🔗 **Webhook Handler** — Meta-compliant webhook verification and processing
- 🧪 **Built-in Reply Tester** — Test bot responses without using WhatsApp
- 🎨 **Modern UI** — Clean white theme with Times New Roman typography

## 🚀 Quick Start

### Prerequisites
- Python 3.8 or higher
- A Facebook account (for Meta Developers access)

### 1. Setup Environment
```bash
# Clone or download the project
cd whatsapp-bot

# Create virtual environment
python -m venv venv
venv\Scripts\activate  # On Windows: venv\Scripts\activate
# On Mac/Linux: source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### 2. Start the Bot
```bash
python app.py
```
Visit: http://localhost:5000

### 3. Get WhatsApp API Access

#### Option A: Meta Developers (Recommended)
1. Go to [developers.facebook.com](https://developers.facebook.com)
2. Create new app → Add WhatsApp product
3. Get free phone number from Meta
4. Generate access token (permanent recommended)

#### Option B: Alternative Providers
- **Twilio** - Easier signup, free trial credits
- **360dialog** - Business-focused features
- **MessageBird** - Multi-channel support

### 4. Configure Your Bot
1. Go to **Settings** page: http://localhost:5000/settings
2. Fill in your API credentials:
   - **Phone Number ID**: From Meta WhatsApp → API Setup
   - **Access Token**: Your permanent access token
   - **Verify Token**: Any random string (e.g., `MY_SECRET_ABC123`)
3. Click **"Save changes"**

### 5. Set Up Webhook

#### For Testing (ngrok)
```bash
ngrok http 5000
```
Copy the HTTPS URL: `https://abc123.ngrok.io`

#### Configure in Meta
- Meta Developers → Your App → WhatsApp → Configuration
- Webhook URL: `https://abc123.ngrok.io/webhook`
- Verify Token: Same string from Settings
- Subscribe to: **messages**

### 6. Test Your Bot
1. Add test phone numbers in Meta App → WhatsApp → API Setup
2. Send a WhatsApp message to your Meta number
3. Watch messages appear in the Dashboard!

## 📁 Project Structure

```
whatsapp-bot/
├── app.py              # Main Flask application
├── config.json         # Auto-generated configuration
├── messages.json       # Auto-generated message logs
├── requirements.txt    # Python dependencies
└── templates/
    ├── base.html       # Base layout with sidebar
    ├── dashboard.html  # Main dashboard page
    ├── settings.html   # API credentials and bot settings
    ├── rules.html      # Auto-reply rule management
    ├── send.html       # Manual message composer
    └── logs.html       # Message history viewer
```

## 🎯 How to Use

### Dashboard (Overview)
- View message statistics and recent activity
- Quick access to all features
- Real-time updates every 30 seconds

### Auto-Replies
- Add keyword-based reply rules
- Use WhatsApp formatting: `*bold*`, `_italic_`, `~strikethrough~`
- Rules are case-insensitive
- First match wins

### Manual Messages
- Compose messages with live preview
- Quick templates for common responses
- Send to any WhatsApp number

### Message Logs
- View complete conversation history
- Filter by direction (sent/received/failed)
- Clear logs when needed

## 🔌 API Endpoints

| Method | URL | Description |
|--------|-----|-------------|
| GET/POST | `/webhook` | Meta webhook (verification + message processing) |
| GET | `/api/stats` | JSON statistics |
| GET | `/api/messages` | JSON message log |
| POST | `/api/test-reply` | Test bot response |
| POST | `/api/clear-logs` | Clear all message logs |

## ⚙️ Configuration

### API Credentials
- **Phone Number ID**: Meta WhatsApp phone number identifier
- **Access Token**: Permanent access token for API calls
- **Verify Token**: Random string for webhook security

### Bot Settings
- **Bot Name**: Display name for your bot
- **Greeting Message**: Welcome message for new users
- **Fallback Message**: Response when no keyword matches
- **Auto-Reply Toggle**: Enable/disable automatic responses

## 💡 Pro Tips

### Auto-Reply Best Practices
- Keep responses concise and helpful
- Use emojis for friendly tone
- Include contact information when relevant
- Test rules with the built-in reply tester

### Business Use Cases
- **Restaurants**: Hours, menu, location, reservations
- **E-commerce**: Order status, shipping info, returns
- **Service Providers**: Appointments, quotes, FAQs
- **Real Estate**: Property info, scheduling, inquiries

### Advanced Features
- Use ngrok for testing without public server
- Deploy to Render/Railway for free hosting
- Extend with databases for persistent storage
- Add AI responses with OpenAI integration

## 🔧 Troubleshooting

### Common Issues

**Webhook not verifying?**
- Check ngrok is running and accessible
- Verify token matches exactly in Settings and Meta
- Ensure webhook URL is correct: `https://your-domain.com/webhook`

**Messages not sending?**
- Verify access token is permanent (not 24-hour temporary)
- Check phone number ID is correct
- Ensure webhook is properly configured

**Not receiving messages?**
- Confirm you're subscribed to "messages" field
- Check test phone numbers are added in Meta
- Verify webhook URL is accessible

### Getting Help
- Check the browser console for JavaScript errors
- Review Flask server logs for API issues
- Test with the built-in reply tester

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📞 Support

If you encounter issues:
1. Check this README for solutions
2. Review the troubleshooting section
3. Open an issue on GitHub

---

**Built with ❤️ using Python Flask and Meta WhatsApp Cloud API**
