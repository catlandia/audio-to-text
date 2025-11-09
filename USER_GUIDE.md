# Audio to Text - User Guide

## Getting Started

### First Time Setup

1. **Install the application** by running the installation script:
   - **Linux/Mac:** `./install.sh`
   - **Windows:** Double-click `install.bat`

2. **Wait for installation** - The first time you run the installer, it will:
   - Create a virtual environment
   - Download and install all required Python packages
   - This may take 5-10 minutes depending on your internet speed

3. **Run the application:**
   - **Linux/Mac:** `./run.sh`
   - **Windows:** Double-click `run.bat`
   - Or manually: Activate venv and run `python audio_to_text.py`

## Using the Application

### Step 1: Select Your Audio File

1. Click the **"Browse..."** button
2. Navigate to your audio file
3. Supported formats: MP3, WAV, M4A, FLAC, OGG, AAC, WMA, OPUS
4. The file path will appear in the text field

### Step 2: Choose Settings

#### Language Selection

**Option A: Auto-detect (Recommended)**
- Leave the language as "Auto-detect"
- The app will automatically identify the spoken language
- Works for 99+ languages
- Best for unknown or multilingual content

**Option B: Manual Selection**
- Select a specific language from the dropdown
- Provides slightly better accuracy when you know the language
- Useful for accents or mixed audio

**Available Languages:**
- English, Spanish, French, German, Italian, Portuguese
- Russian, Chinese, Japanese, Korean, Arabic, Hindi
- Turkish, Dutch, Polish, Ukrainian, Swedish, Czech
- And 20+ more languages!

#### Model Size Selection

Choose based on your needs:

| Model | Best For | Speed | Accuracy | RAM Required |
|-------|----------|-------|----------|--------------|
| **Tiny** | Quick drafts, testing | Very Fast | Good | ~1 GB |
| **Base** | General use, daily tasks | Fast | Better | ~1 GB |
| **Small** | Balanced performance | Medium | Great | ~2 GB |
| **Medium** | Professional transcription | Slow | Excellent | ~5 GB |
| **Large** | Critical accuracy needs | Very Slow | Best | ~10 GB |

**Recommendation:**
- **Start with Base** - Good balance of speed and accuracy
- **Use Small** - For important work
- **Use Tiny** - For quick tests or slow computers
- **Use Medium/Large** - For professional or critical work

#### Audio Filters (Optional)

**Noise Reduction**
- ✅ Enable for: Recordings with background noise, hiss, or static
- ❌ Skip for: Clean studio recordings
- Effect: Reduces background noise, may slightly affect voice quality

**Normalize Audio**
- ✅ Enable for: Recordings with inconsistent volume, quiet audio
- ❌ Skip for: Already well-balanced audio
- Effect: Adjusts volume levels for consistency

**Pro Tip:** When in doubt, try without filters first. Enable them only if transcription quality is poor.

### Step 3: Transcribe

1. Click **"Transcribe Audio"** button
2. Wait while the app processes your audio:
   - First time: The model will be downloaded (this happens once)
   - Loading model: Takes 5-30 seconds
   - Transcribing: Depends on audio length and model size
3. Progress bar shows activity
4. Status updates appear at the bottom
5. When complete, transcription appears in the results box

**Transcription Time Estimates:**
- **Tiny/Base:** ~1-2 minutes per hour of audio
- **Small:** ~3-5 minutes per hour of audio
- **Medium:** ~10-15 minutes per hour of audio
- **Large:** ~20-30 minutes per hour of audio

### Step 4: Review and Export

**Review Transcription:**
- Read the transcription in the results box
- Scroll to see all content
- Copy text directly from the box if needed

**Export Options:**

**Save as TXT**
- Plain text file
- Best for: Simple transcriptions, editing in word processors
- Contains only the transcribed text

**Save as SRT**
- Subtitle file format
- Best for: Video subtitles, timestamped transcriptions
- Includes timing information for each sentence
- Can be imported into video editors

**Clear**
- Clears the current transcription
- Use when starting a new transcription

## Tips and Best Practices

### For Best Transcription Quality

1. **Use good audio quality**
   - Clear recordings work best
   - Minimize background noise at recording time
   - Use proper microphone placement

2. **Choose the right model**
   - Larger models = better accuracy
   - Start with Base, upgrade if needed

3. **Specify language when possible**
   - Manual language selection improves accuracy
   - Especially helpful for accents

4. **Split long recordings**
   - For files over 1 hour, consider splitting
   - Helps with processing time and memory

### Performance Tips

1. **Model Downloads (One-time)**
   - Models download automatically on first use
   - Cached locally - no re-download needed
   - Location: `~/.cache/whisper/`

2. **Speed Up Transcription**
   - Use smaller models (Tiny or Base)
   - Close other applications to free RAM
   - Use GPU if available (automatic)

3. **Memory Issues**
   - Use Tiny or Base model
   - Close other applications
   - Process shorter audio segments

4. **CPU vs GPU**
   - GPU (NVIDIA): Much faster, auto-detected
   - CPU: Slower but works on all computers
   - No configuration needed - app chooses automatically

## Troubleshooting

### Common Issues

**"FFmpeg not found" error**
- Install FFmpeg:
  - Ubuntu/Debian: `sudo apt install ffmpeg`
  - Mac: `brew install ffmpeg`
  - Windows: Download from ffmpeg.org

**Out of memory error**
- Switch to a smaller model (Tiny or Base)
- Close other applications
- Process shorter audio files
- Restart the application

**Slow transcription**
- This is normal for larger models
- Use smaller model for faster results
- GPU acceleration auto-enables if available

**Poor transcription quality**
- Try a larger model (Medium or Large)
- Enable Noise Reduction filter
- Ensure audio is clear and audible
- Select specific language instead of auto-detect

**Model download fails**
- Check internet connection
- Check disk space (need 500MB - 2GB)
- Retry the transcription

**Application won't start**
- Make sure Python 3.8+ is installed
- Run installation script again
- Check that venv is activated

### Error Messages

**"Please select a valid audio file"**
- You need to browse and select an audio file first

**"Failed to load model"**
- Check internet connection (for first download)
- Check available disk space
- Try restarting the application

**"Transcription failed"**
- Check audio file is not corrupted
- Try without filters first
- Try a different model size

## Keyboard Shortcuts

- **Ctrl+C / Cmd+C**: Copy selected text from results
- **Ctrl+A / Cmd+A**: Select all text in results (when focused)

## File Locations

- **Models:** `~/.cache/whisper/` (Linux/Mac) or `%USERPROFILE%\.cache\whisper\` (Windows)
- **Temp files:** Automatically cleaned up after processing
- **Exports:** You choose the location when saving

## Privacy and Offline Use

- ✅ **100% Offline** after initial model download
- ✅ **No data sent** to any servers
- ✅ **Complete privacy** - all processing is local
- ✅ **No internet required** for transcription (after setup)

## Supported Audio Formats

- MP3 (.mp3)
- WAV (.wav)
- M4A (.m4a)
- FLAC (.flac)
- OGG (.ogg)
- AAC (.aac)
- WMA (.wma)
- OPUS (.opus)

## Advanced Usage

### Command Line

You can also run the application from command line:

```bash
# Activate virtual environment
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate.bat  # Windows

# Run application
python audio_to_text.py
```

### Updating the Application

```bash
# Pull latest changes (if using git)
git pull

# Update dependencies
source venv/bin/activate  # or venv\Scripts\activate.bat
pip install -r requirements.txt --upgrade
```

## FAQ

**Q: Is this really free?**
A: Yes! Completely free and open source.

**Q: Do I need internet?**
A: Only for initial setup and model download. After that, 100% offline.

**Q: How accurate is it?**
A: Very accurate! Uses OpenAI's Whisper, state-of-the-art speech recognition.

**Q: Can I use this for commercial purposes?**
A: Yes! MIT License - free for personal and commercial use.

**Q: What languages are supported?**
A: 99+ languages including all major world languages.

**Q: Can I transcribe multiple files?**
A: Yes, but one at a time. Just select a new file after each transcription.

**Q: Where are the models stored?**
A: In your home directory cache: `~/.cache/whisper/`

**Q: Can I delete the models?**
A: Yes, but they'll re-download when needed. They're cached for performance.

## Getting Help

If you encounter issues:

1. Check this user guide
2. Review the troubleshooting section
3. Check the README.md file
4. Ensure all requirements are installed
5. Try restarting the application

## Updates and Improvements

This application is actively maintained. Future updates may include:
- Batch processing multiple files
- Real-time transcription from microphone
- Speaker identification
- More export formats (VTT, JSON, DOCX)
- Custom vocabulary/terminology
- Punctuation and formatting controls

Enjoy your offline transcription app!
