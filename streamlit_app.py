# VoiceBot UI with Streamlit
import os
import streamlit as st
import tempfile
from pathlib import Path

# Try to load from .env file
try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass  # dotenv not installed, skip

from brain_of_doctor import encode_image, analyze_image_with_query
from voice_of_agent import transcribe_with_groq
from voice_of_doctor import text_to_speech_with_gtts

# Doctor system prompt
system_prompt = """You have to act as a professional doctor, i know you are not but this is for learning purpose. 
What's in this image? Do you find anything wrong with it medically? 
If you make a differential, suggest some remedies for them. Do not add any numbers or special characters in 
your response. Your response should be in one long paragraph. Also always answer as if you are answering to a real person.
Do not say 'In the image I see' but say 'With what I see, I think you have ....'
Do not respond as an AI model in markdown, your answer should mimic that of an actual doctor, not an AI bot. 
Keep your answer concise (max 2 sentences). No preamble — start your answer right away please.
"""

# Page configuration
st.set_page_config(
    page_title="AI Doctor with Vision and Voice",
    page_icon="🩺",
    layout="wide"
)

# Title
st.title("🩺 AI Doctor with Vision and Voice")
st.markdown("Record your voice and optionally upload a medical image for analysis.")

# Initialize session state
if 'processing' not in st.session_state:
    st.session_state.processing = False
if 'groq_api_key' not in st.session_state:
    st.session_state.groq_api_key = os.environ.get("GROQ_API_KEY", "")

# Sidebar for API key configuration
with st.sidebar:
    st.header("⚙️ Configuration")
    st.markdown("### API Key Setup")
    
    # Get API key from environment or user input
    env_api_key = os.environ.get("GROQ_API_KEY", "")
    
    if env_api_key:
        st.success("✅ API Key found in environment")
        api_key = st.text_input(
            "GROQ API Key",
            value=st.session_state.groq_api_key or env_api_key,
            type="password",
            help="Enter your GROQ API key or set GROQ_API_KEY environment variable",
            key="api_key_input"
        )
    else:
        st.warning("⚠️ No API Key in environment")
        api_key = st.text_input(
            "GROQ API Key",
            value=st.session_state.groq_api_key,
            type="password",
            help="Enter your GROQ API key. Get one at https://console.groq.com/",
            key="api_key_input"
        )
    
    if api_key:
        st.session_state.groq_api_key = api_key
        st.success("✅ API Key saved in session")
    else:
        st.error("❌ Please enter your GROQ API Key")
    
    st.markdown("---")
    st.markdown("### Instructions")
    st.markdown("""
    1. Enter your GROQ API Key in the field above
    2. Record your voice or upload audio
    3. Optionally upload a medical image
    4. Click Submit to process
    """)

# Main content
col1, col2 = st.columns(2)

with col1:
    st.header("Input")
    
    # Audio recording
    st.subheader("Record your voice")
    audio_data = st.audio_input("Click to record audio", label_visibility="collapsed")
    
    # Display recorded audio if available
    if audio_data:
        st.audio(audio_data, format="audio/wav")
        st.success("✅ Audio recorded successfully!")
    
    # Image upload
    st.subheader("Upload medical image (optional)")
    uploaded_image = st.file_uploader(
        "Choose an image file",
        type=['jpg', 'jpeg', 'png'],
        label_visibility="collapsed"
    )
    
    if uploaded_image:
        st.image(uploaded_image, caption="Uploaded Image", use_container_width=True)
    
    # Submit button
    submit_button = st.button("Submit", type="primary", use_container_width=True)

with col2:
    st.header("Output")
    
    # Placeholder for results
    speech_text = st.empty()
    doctor_response = st.empty()
    audio_output = st.empty()

# Process inputs when submit is clicked
if submit_button and not st.session_state.processing:
    # Check for API key
    api_key = st.session_state.groq_api_key or os.environ.get("GROQ_API_KEY")
    if not api_key:
        st.error("❌ Please enter your GROQ API Key in the sidebar first!")
    elif audio_data is None:
        st.error("❌ Please record some audio first!")
    else:
        st.session_state.processing = True
        
        # Set API key in environment for functions that use it
        original_api_key = os.environ.get("GROQ_API_KEY")
        os.environ["GROQ_API_KEY"] = api_key
        
        with st.spinner("Processing your request..."):
            try:
                # Save audio to temporary file
                # st.audio_input() returns bytes directly
                with tempfile.NamedTemporaryFile(delete=False, suffix=".wav") as tmp_audio:
                    if hasattr(audio_data, 'read'):
                        tmp_audio.write(audio_data.read())
                    else:
                        # audio_data is already bytes
                        tmp_audio.write(audio_data)
                    tmp_audio_path = tmp_audio.name
                
                # Step 1: Transcribe speech
                with st.spinner("Transcribing audio..."):
                    speech_to_text_output = transcribe_with_groq(
                        stt_model="whisper-large-v3",
                        audio_filepath=tmp_audio_path,
                        GROQ_API_KEY=api_key
                    )
                
                speech_text.markdown(f"**Speech to Text:**\n\n{speech_to_text_output}")
                
                # Step 2: Save and encode image if provided
                image_filepath = None
                if uploaded_image:
                    with tempfile.NamedTemporaryFile(delete=False, suffix=Path(uploaded_image.name).suffix) as tmp_image:
                        tmp_image.write(uploaded_image.read())
                        image_filepath = tmp_image.name
                
                # Step 3: Analyze image (if provided)
                with st.spinner("Analyzing with AI doctor..."):
                    if image_filepath:
                        doctor_response_text = analyze_image_with_query(
                            query=system_prompt + " " + speech_to_text_output,
                            encoded_image=encode_image(image_filepath),
                            model="meta-llama/llama-4-scout-17b-16e-instruct"
                        )
                    else:
                        doctor_response_text = "No image provided for me to analyze."
                
                doctor_response.markdown(f"**Doctor's Response:**\n\n{doctor_response_text}")
                
                # Step 4: Convert doctor's response to speech
                with st.spinner("Generating doctor's voice..."):
                    output_audio_path = "final.mp3"
                    text_to_speech_with_gtts(
                        input_text=doctor_response_text,
                        output_filepath=output_audio_path
                    )
                    
                    # Display audio player
                    if os.path.exists(output_audio_path):
                        with open(output_audio_path, "rb") as audio_file:
                            audio_bytes = audio_file.read()
                            audio_output.audio(audio_bytes, format="audio/mpeg", autoplay=True)
                            st.success("✅ Processing complete!")
                
                # Cleanup temporary files
                try:
                    os.unlink(tmp_audio_path)
                    if image_filepath:
                        os.unlink(image_filepath)
                except:
                    pass
                
            except Exception as e:
                st.error(f"❌ Error processing inputs: {str(e)}")
                st.exception(e)
            finally:
                # Restore original API key if it existed
                if original_api_key is not None:
                    os.environ["GROQ_API_KEY"] = original_api_key
                elif "GROQ_API_KEY" in os.environ:
                    del os.environ["GROQ_API_KEY"]
                st.session_state.processing = False

# Footer
st.markdown("---")
st.markdown("### Troubleshooting")
st.markdown("""
- Make sure your browser has microphone permissions enabled
- Use Chrome or Edge for best compatibility  
- If recording doesn't work, try refreshing the page
- Check browser console (F12) for any errors
- Ensure you have a valid GROQ_API_KEY set in your environment
""")

