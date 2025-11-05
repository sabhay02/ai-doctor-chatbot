# Streamlit AI Doctor App

## How to Run

1. **Install Streamlit** (if not already installed):
   ```bash
   pip install streamlit
   ```

2. **Run the Streamlit app**:
   ```bash
   streamlit run streamlit_app.py
   ```

3. The app will open automatically in your browser at `http://localhost:8501`

## Features

- **Audio Recording**: Uses Streamlit's built-in `st.audio_input()` component which is more reliable than Gradio
- **Image Upload**: Upload medical images for analysis
- **Real-time Processing**: Shows progress indicators during processing
- **Better UX**: Cleaner interface with better error handling

## Requirements

- Streamlit 1.28+ (for `st.audio_input()` support)
- All other dependencies remain the same (groq, gtts, etc.)

## Troubleshooting

If `st.audio_input()` doesn't work:
1. Update Streamlit: `pip install --upgrade streamlit`
2. Make sure you're using Streamlit 1.28 or higher
3. Check browser microphone permissions

