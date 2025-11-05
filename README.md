# 🩺 AI Doctor with Vision and Voice

An intelligent medical consultation chatbot that combines voice recording, image analysis, and AI-powered medical insights. Built with Streamlit, this application allows users to record their symptoms via voice, upload medical images, and receive AI-generated doctor responses with voice output.

## ✨ Features

- **🎤 Voice Recording**: Record your symptoms or questions directly through the browser
- **📸 Image Analysis**: Upload medical images (skin conditions, wounds, etc.) for visual analysis
- **🤖 AI-Powered Analysis**: Uses Groq's Llama models for medical image analysis and consultation
- **📝 Speech-to-Text**: Automatic transcription of voice recordings using Whisper Large V3
- **🔊 Text-to-Speech**: Converts doctor's responses to natural-sounding speech
- **💬 Conversational Interface**: Clean, user-friendly Streamlit interface with real-time feedback

## 🛠️ Technology Stack

- **Frontend**: Streamlit
- **AI Models**:
  - Groq API (Llama 4 Scout 17B for vision analysis)
  - Whisper Large V3 (Speech-to-Text)
- **Text-to-Speech**: Google Text-to-Speech (gTTS)
- **Image Processing**: Base64 encoding for multimodal inputs

## 📋 Prerequisites

- Python 3.8 or higher
- Groq API key ([Get one here](https://console.groq.com/))
- Microphone access (for voice recording)
- Modern web browser (Chrome, Edge, or Firefox recommended)

## 🚀 Installation

1. **Clone the repository** (or download the project files):

   ```bash
   git clone <repository-url>
   cd ai-doctor-chatbot
   ```

2. **Install required dependencies**:

   Using requirements.txt (recommended):

   ```bash
   pip install -r requirements.txt
   ```

   Or install manually:

   ```bash
   pip install streamlit groq gtts python-dotenv pydub SpeechRecognition
   ```

3. **Set up environment variables**:

   Create a `.env` file in the project root:

   ```env
   GROQ_API_KEY=your-groq-api-key-here
   ```

   Or set it as an environment variable:

   **Windows (PowerShell):**

   ```powershell
   $env:GROQ_API_KEY="your-api-key-here"
   ```

   **Windows (CMD):**

   ```cmd
   set GROQ_API_KEY=your-api-key-here
   ```

   **Linux/Mac:**

   ```bash
   export GROQ_API_KEY="your-api-key-here"
   ```

## 🎯 Usage

1. **Start the Streamlit application**:

   ```bash
   streamlit run streamlit_app.py
   ```

2. **Open your browser**:

   - The app will automatically open at `http://localhost:8501`
   - If it doesn't, navigate to the URL manually

3. **Configure API Key** (if not set in environment):

   - Click the sidebar (or press `Ctrl + B`)
   - Enter your Groq API key in the password field
   - Click outside the field to save

4. **Record your voice**:

   - Click the microphone button to start recording
   - Speak your symptoms or questions
   - Click stop when finished
   - The recorded audio will appear and can be played back

5. **Upload an image** (optional):

   - Click "Choose an image file"
   - Select a medical image (JPG, JPEG, or PNG)
   - The image will be displayed for review

6. **Submit for analysis**:
   - Click the "Submit" button
   - Wait for processing (transcription → analysis → TTS generation)
   - View the results:
     - Your transcribed speech
     - Doctor's AI-generated response
     - Listen to the doctor's voice response

## 📁 Project Structure

```
ai-doctor-chatbot/
├── streamlit_app.py          # Main Streamlit application
├── brain_of_doctor.py        # Image analysis and encoding functions
├── voice_of_agent.py          # Speech-to-text transcription functions
├── voice_of_doctor.py         # Text-to-speech generation functions
├── requirements.txt           # Python dependencies
├── README.md                  # This file
├── STREAMLIT_README.md        # Quick start guide for Streamlit
├── .env                       # Environment variables (create this)
└── [generated files]          # final.mp3, input_audio.wav, etc.
```

## 🔧 Configuration

### API Keys

The application requires a Groq API key. You can:

1. **Set it in `.env` file** (recommended):

   ```env
   GROQ_API_KEY=your-key-here
   ```

2. **Enter it in the Streamlit sidebar** when running the app

3. **Set as environment variable** before running:
   ```bash
   export GROQ_API_KEY="your-key-here"
   streamlit run streamlit_app.py
   ```

### Models Used

- **Speech-to-Text**: `whisper-large-v3`
- **Vision Analysis**: `meta-llama/llama-4-scout-17b-16e-instruct`

## 🐛 Troubleshooting

### Audio Recording Issues

- **Microphone not working**:

  - Check browser permissions (allow microphone access)
  - Use Chrome or Edge for best compatibility
  - Try refreshing the page (Ctrl+F5)

- **Recording doesn't appear**:
  - Make sure you click "Stop" after recording
  - Check browser console (F12) for errors
  - Ensure you have a stable internet connection

### API Key Errors

- **"API key not found"**:
  - Enter your API key in the sidebar
  - Or set `GROQ_API_KEY` environment variable
  - Or create a `.env` file with your key

### Other Issues

- **Page becomes unresponsive**:

  - Refresh the page (Ctrl+F5)
  - Check browser console for errors
  - Ensure Groq API key is valid

- **Image upload fails**:
  - Supported formats: JPG, JPEG, PNG
  - Check file size (very large images may fail)
  - Ensure image file is not corrupted

## ⚠️ Important Disclaimer

**This application is for educational and learning purposes only.**

- **NOT a replacement for professional medical advice**: The AI doctor is not a real medical professional
- **NOT for emergency situations**: Do not use this app for life-threatening conditions
- **Consult real doctors**: Always consult qualified healthcare professionals for actual medical concerns
- **No medical diagnosis**: The responses are AI-generated and should not be considered medical diagnoses
- **Use at your own risk**: The developers are not responsible for any decisions made based on this application

## 📝 Notes

- The application uses temporary files for processing (automatically cleaned up)
- Audio files are saved as WAV format for transcription
- Doctor's responses are saved as MP3 files for playback
- The app requires an active internet connection for API calls

## 🔐 Security

- API keys are stored in session state (not persisted)
- Temporary files are automatically deleted after processing
- Audio and image data are processed locally before sending to APIs
- Consider using environment variables or secure secret management for production

## 📚 Dependencies

- `streamlit` - Web application framework
- `groq` - Groq API client for AI models
- `gtts` - Google Text-to-Speech
- `python-dotenv` - Environment variable management
- `pydub` - Audio processing (optional, for advanced features)
- `SpeechRecognition` - Speech recognition library (optional)

## 🤝 Contributing

Feel free to submit issues, fork the repository, and create pull requests for any improvements.

## 📄 License

This project is for educational purposes. Please ensure compliance with Groq's API terms of service and medical regulations in your jurisdiction.

## 🙏 Acknowledgments

- Groq for providing fast AI inference API
- Streamlit for the excellent framework
- Google for gTTS service
- OpenAI for Whisper model architecture

---

**Made with ❤️ for learning and education**
