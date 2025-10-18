# CodeRed - AI-Powered Career Development Platform

<div align="center">
  <img src="https://img.shields.io/badge/python-3.8+-blue.svg" alt="Python Version">
  <img src="https://img.shields.io/badge/streamlit-1.24.0-FF4B4B.svg" alt="Streamlit Version">
  <img src="https://img.shields.io/badge/license-MIT-green.svg" alt="License">
</div>

## 🚀 Overview

CodeRed is a comprehensive AI-powered career development platform designed to help professionals enhance their skills, prepare for interviews, and accelerate their career growth. The platform combines advanced AI technologies with interactive learning experiences to provide a personalized career development journey.

## ✨ Features

### 📄 Resume Tools

- **Resume Builder**: Create ATS-friendly resumes with AI assistance
- **Resume Analysis**: Get detailed insights and improvement recommendations
- **PDF Viewer**: View and edit PDF documents seamlessly
- **Potential Quotient (PQ)**: Calculate your career potential score

### 🎮 Interview Preparation

- **Interview Game**: Practice with interactive coding challenges
- **AI Interviewer**: Get real-time feedback from our AI-powered mock interviewer
- **Scenario Solver**: Tackle real-world problem-solving scenarios
- **System Design Challenges**: Master architectural design patterns

### 👨‍🏫 Career Development

- **Career Coach**: Receive personalized guidance and action plans
- **Learning Playlist**: Access curated learning resources
- **Progress Tracking**: Monitor your skill development
- **Skill Development Plans**: Get customized learning paths

### ⚡ Advanced Training

- **Time Dilation Training**: Enhance time perception and management
- **Chronological Arbitrage**: Improve cognitive processing speed
- **Neural Pattern Recognition**: Develop advanced pattern recognition skills
- **Flow State Development**: Master optimal performance states

## 🛠️ Installation

1. Clone the repository:

```bash
git clone https://github.com/yourusername/codered.git
cd codered
```

2. Create and activate a virtual environment:

```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Set up environment variables:
  Create a `.env` file in the root directory (or copy `.env.example`) and provide your Gemini (Google Generative AI) key:

```
# Google Gemini / Generative AI key (used by all modules)
GEMINI_API_KEY=your_gemini_api_key
```

## 🚀 Usage

1. Start the application:

```bash
streamlit run app.py
```

2. Open your browser and navigate to:

```
http://localhost:8501
```

3. Select features from the navigation menu to begin your career development journey.

## 🏗️ Project Structure

```
codered/
├── app.py                 # Main application file
├── requirements.txt       # Project dependencies
├── .env                  # Environment variables
├── modules/              # Core modules
│   ├── career_coach.py   # Career coaching functionality
│   ├── interview_game.py # Interview preparation games
│   ├── time_dilation.py  # Time perception training
│   ├── chronological_arbitrage.py  # Advanced training
│   └── ...
└── assets/              # Static assets
    ├── images/          # Image resources
    └── styles/          # CSS styles
```

## 🤝 Contributing

We welcome contributions! Please follow these steps:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- OpenAI for providing the GPT models
- Google for the Gemini API
- Streamlit for the amazing web framework
- All contributors who have helped shape CodeRed

## 📞 Support

For support, please:

1. Check the [documentation](docs/)
2. Open an issue
3. Contact the maintainers

## 🔮 Future Roadmap

- [ ] Enhanced AI interview simulations
- [ ] Mobile application development
- [ ] Integration with popular learning platforms
- [ ] Advanced analytics dashboard
- [ ] Team collaboration features

---

<div align="center">
  Made with ❤️ by the CodeRed Team
</div>
