# 🏏 Cricket Assistant AI

A friendly, intelligent AI-powered assistant that helps you explore results, player statistics, and squad details for the Chennai Super Kings (CSK) in IPL 2024–2025.

## ✨ Features

- 🔍 **Match Summaries** - Get results and scores for CSK matches.
- 📊 **Player Statistics** - View batting and bowling stats for the team.
- 👥 **Squad Information** - See the current roster, captain, and coach details.
- 💬 **Conversational Interface** - Natural language interaction for all your cricket queries.
- 🎨 **Modern UI** - Clean, responsive design for a great user experience.

## 🚀 Getting Started

Please refer to the [SETUP_GUIDE.md](SETUP_GUIDE.md) for detailed installation and usage instructions.

## 🛠️ Technical Stack

- **Backend**: Python (Flask)
- **Frontend**: HTML5, CSS3 (Vanilla), JavaScript (Vanilla)
- **Data Source**: IPL 2024–2025 CSK Dataset (PDF processed to JSON)

## 🏏 Data Processing

The chatbot processes data from **IPL_2024_2025_CSK_Complete_Dataset.pdf** into `data/ipl_csk_data.json`.

**To refresh the data:**
1. Place the PDF in your **Downloads** folder.
2. Run: `py -m data.load_ipl_data`
3. Restart the Flask app.

---

**Enjoy your Cricket Assistant! 🏏🔥**
