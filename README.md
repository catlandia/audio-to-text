# Audio to Text - Offline Transcription App

A free, offline audio transcription application that converts speech to text using OpenAI's Whisper model.

## Features

- **100% Offline** - No internet connection required after installation
- **Free & Open Source** - Completely free to use
- **Multi-language Support** - Supports 99+ languages
- **Auto Language Detection** - Automatically detects the spoken language
- **Manual Language Selection** - Choose the language manually for better accuracy
- **Audio Filters** - Optional noise reduction and audio enhancement
- **User-Friendly GUI** - Simple, intuitive interface
- **Multiple Formats** - Supports MP3, WAV, M4A, FLAC, OGG, and more
- **Export Options** - Save as TXT, SRT (subtitles), or VTT

## Supported Languages

Arabic, Chinese, English, French, German, Hindi, Italian, Japanese, Korean, Portuguese, Russian, Spanish, Turkish, and 85+ more languages.

## Installation

### Prerequisites

- Python 3.8 or higher
- FFmpeg (for audio processing)

### Quick Setup

1. **Clone the repository:**
   ```bash
   git clone <repository-url>
   cd audio-to-text
   ```

2. **Run the installation script:**
   ```bash
   # On Linux/Mac
   chmod +x install.sh
   ./install.sh

   # On Windows
   install.bat
   ```

### Manual Installation

1. **Install FFmpeg:**
   - **Ubuntu/Debian:** `sudo apt install ffmpeg`
   - **Mac:** `brew install ffmpeg`
   - **Windows:** Download from [ffmpeg.org](https://ffmpeg.org/download.html)

2. **Install Python dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Download Whisper model (automatic on first run):**
   The app will download the model on first use. Models are cached locally.

## Usage

### Start the Application

```bash
python audio_to_text.py
```

### Using the GUI

1. **Select Audio File** - Click "Browse" to choose your audio file
2. **Choose Language** - Select "Auto-detect" or pick a specific language
3. **Select Model Size** - Choose based on accuracy vs speed:
   - **Tiny** - Fastest, less accurate (~1GB RAM)
   - **Base** - Fast, decent accuracy (~1GB RAM)
   - **Small** - Balanced (~2GB RAM)
   - **Medium** - High accuracy (~5GB RAM)
   - **Large** - Best accuracy (~10GB RAM)
4. **Apply Filters** (optional) - Enable noise reduction if needed
5. **Transcribe** - Click to start transcription
6. **Export** - Save the transcription as TXT, SRT, or VTT

## Model Sizes

| Model  | Size  | RAM    | Speed      | Accuracy |
|--------|-------|--------|------------|----------|
| Tiny   | 39 MB | ~1 GB  | Very Fast  | Good     |
| Base   | 74 MB | ~1 GB  | Fast       | Better   |
| Small  | 244 MB| ~2 GB  | Medium     | Great    |
| Medium | 769 MB| ~5 GB  | Slow       | Excellent|
| Large  | 1.5 GB| ~10 GB | Very Slow  | Best     |

## System Requirements

- **Minimum:** 4GB RAM, Python 3.8+
- **Recommended:** 8GB RAM for better performance
- **Storage:** 500MB - 2GB for models (downloaded once)

## Troubleshooting

### FFmpeg not found
Make sure FFmpeg is installed and in your system PATH.

### Out of memory
Use a smaller model (tiny or base) or process shorter audio files.

### Slow transcription
This is normal for larger models. Use a smaller model for faster results.

## License

MIT License - Free for personal and commercial use.

## Credits

Built with [OpenAI Whisper](https://github.com/openai/whisper) - Open source speech recognition model.
