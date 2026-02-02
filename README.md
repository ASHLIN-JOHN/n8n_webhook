# n8n Webhook - Username Form

A simple web application that collects usernames via an HTML form and sends them to an n8n webhook for automation workflows.

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Flask](https://img.shields.io/badge/Flask-3.0+-green.svg)
![n8n](https://img.shields.io/badge/n8n-webhook-orange.svg)

## 📋 Features

- ✅ Beautiful, responsive HTML form
- ✅ Flask backend server
- ✅ Sends data to n8n webhook
- ✅ Error handling and status messages
- ✅ Easy to configure and deploy

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- pip (Python package manager)
- n8n account (cloud or self-hosted)

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/YOUR_USERNAME/n8n-webhook.git
   cd n8n-webhook
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv .venv
   ```

3. **Activate the virtual environment**
   
   - **Windows:**
     ```bash
     .venv\Scripts\activate
     ```
   - **macOS/Linux:**
     ```bash
     source .venv/bin/activate
     ```

4. **Install dependencies**
   ```bash
   pip install flask requests
   ```

### Configuration

1. Open `main.py` and update the n8n webhook URL:
   ```python
   N8N_WEBHOOK_URL = "YOUR_N8N_WEBHOOK_URL_HERE"
   ```

2. Replace with your actual n8n webhook URL (e.g., `https://your-n8n.app.n8n.cloud/webhook/xxxxx`)

### Running the Application

```bash
python main.py
```

The server will start at `http://localhost:5000`

## 🔗 Setting Up n8n Webhook

1. Log in to your n8n instance
2. Create a new workflow
3. Add a **Webhook** trigger node
4. Configure the webhook:
   - HTTP Method: `POST`
   - Path: Choose a custom path (e.g., `username-form`)
5. Copy the webhook URL
6. Paste it in `main.py` as `N8N_WEBHOOK_URL`
7. Add your desired automation nodes after the webhook
8. Activate the workflow

## 📨 Data Format

The form sends JSON data to n8n in this format:

```json
{
  "username": "entered_username"
}
```

## 📁 Project Structure

```
n8n-webhook/
├── main.py          # Flask server & n8n integration
├── main.html        # Frontend form
├── README.md        # This file
└── .venv/           # Virtual environment (not in repo)
```

## 🛠️ API Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/` | GET | Serves the HTML form |
| `/submit` | POST | Receives form data and forwards to n8n |

## 📝 Example n8n Workflow

You can extend your n8n workflow to:
- Save usernames to a database
- Send welcome emails
- Add users to a mailing list
- Trigger other automations

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

## 🙏 Acknowledgments

- [Flask](https://flask.palletsprojects.com/) - Python web framework
- [n8n](https://n8n.io/) - Workflow automation platform
