#!/usr/bin/env python3
"""
Audio to Text - Offline Transcription Application
A free, offline audio transcription app using OpenAI Whisper
"""

import os
import sys
import tkinter as tk
from tkinter import ttk, filedialog, messagebox, scrolledtext
import threading
import time
from pathlib import Path
from datetime import timedelta

try:
    import whisper
    import torch
    import soundfile as sf
    import noisereduce as nr
    import numpy as np
    from pydub import AudioSegment
except ImportError as e:
    print(f"Error: Missing required package: {e}")
    print("Please run: pip install -r requirements.txt")
    sys.exit(1)


class AudioToTextApp:
    """Main application class for Audio to Text converter"""

    # Supported languages with their codes
    LANGUAGES = {
        "Auto-detect": "auto",
        "English": "en",
        "Spanish": "es",
        "French": "fr",
        "German": "de",
        "Italian": "it",
        "Portuguese": "pt",
        "Russian": "ru",
        "Chinese": "zh",
        "Japanese": "ja",
        "Korean": "ko",
        "Arabic": "ar",
        "Hindi": "hi",
        "Turkish": "tr",
        "Dutch": "nl",
        "Polish": "pl",
        "Ukrainian": "uk",
        "Swedish": "sv",
        "Czech": "cs",
        "Greek": "el",
        "Romanian": "ro",
        "Danish": "da",
        "Finnish": "fi",
        "Hebrew": "he",
        "Hungarian": "hu",
        "Norwegian": "no",
        "Thai": "th",
        "Vietnamese": "vi",
        "Indonesian": "id",
        "Malay": "ms",
        "Persian": "fa",
        "Bengali": "bn",
        "Urdu": "ur",
        "Tamil": "ta",
        "Telugu": "te",
        "Marathi": "mr",
        "Gujarati": "gu",
        "Kannada": "kn",
    }

    # Model sizes with descriptions
    MODELS = {
        "tiny": "Tiny (39 MB, Fast, ~1GB RAM)",
        "base": "Base (74 MB, Faster, ~1GB RAM)",
        "small": "Small (244 MB, Balanced, ~2GB RAM)",
        "medium": "Medium (769 MB, Accurate, ~5GB RAM)",
        "large": "Large (1.5 GB, Best, ~10GB RAM)",
    }

    def __init__(self, root):
        """Initialize the application"""
        self.root = root
        self.root.title("Audio to Text - Offline Transcription")
        self.root.geometry("900x700")
        self.root.resizable(True, True)

        # Variables
        self.audio_file_path = tk.StringVar()
        self.selected_language = tk.StringVar(value="Auto-detect")
        self.selected_model = tk.StringVar(value="base")
        self.apply_noise_reduction = tk.BooleanVar(value=False)
        self.apply_normalize = tk.BooleanVar(value=False)
        self.transcription_text = ""
        self.model = None
        self.is_transcribing = False

        # Setup UI
        self.setup_ui()

    def setup_ui(self):
        """Setup the user interface"""
        # Main container with padding
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))

        # Configure grid weights
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(0, weight=1)
        main_frame.rowconfigure(6, weight=1)

        # Title
        title_label = ttk.Label(
            main_frame,
            text="Audio to Text Converter",
            font=("Helvetica", 18, "bold")
        )
        title_label.grid(row=0, column=0, columnspan=3, pady=(0, 15))

        # File selection section
        file_frame = ttk.LabelFrame(main_frame, text="Audio File", padding="10")
        file_frame.grid(row=1, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=5)
        file_frame.columnconfigure(1, weight=1)

        self.file_entry = ttk.Entry(file_frame, textvariable=self.audio_file_path, state="readonly")
        self.file_entry.grid(row=0, column=0, columnspan=2, sticky=(tk.W, tk.E), padx=(0, 5))

        browse_btn = ttk.Button(file_frame, text="Browse...", command=self.browse_file)
        browse_btn.grid(row=0, column=2, padx=5)

        # Settings section
        settings_frame = ttk.LabelFrame(main_frame, text="Settings", padding="10")
        settings_frame.grid(row=2, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=5)
        settings_frame.columnconfigure(1, weight=1)

        # Language selection
        ttk.Label(settings_frame, text="Language:").grid(row=0, column=0, sticky=tk.W, pady=5)
        language_combo = ttk.Combobox(
            settings_frame,
            textvariable=self.selected_language,
            values=list(self.LANGUAGES.keys()),
            state="readonly",
            width=25
        )
        language_combo.grid(row=0, column=1, sticky=(tk.W, tk.E), padx=5, pady=5)

        # Model selection
        ttk.Label(settings_frame, text="Model Size:").grid(row=1, column=0, sticky=tk.W, pady=5)
        model_combo = ttk.Combobox(
            settings_frame,
            textvariable=self.selected_model,
            values=[self.MODELS[k] for k in self.MODELS.keys()],
            state="readonly",
            width=25
        )
        model_combo.current(1)  # Default to "base"
        model_combo.grid(row=1, column=1, sticky=(tk.W, tk.E), padx=5, pady=5)

        # Filters section
        filters_frame = ttk.LabelFrame(main_frame, text="Audio Filters (Optional)", padding="10")
        filters_frame.grid(row=3, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=5)

        noise_check = ttk.Checkbutton(
            filters_frame,
            text="Noise Reduction (reduces background noise)",
            variable=self.apply_noise_reduction
        )
        noise_check.grid(row=0, column=0, sticky=tk.W, pady=2)

        normalize_check = ttk.Checkbutton(
            filters_frame,
            text="Normalize Audio (adjusts volume levels)",
            variable=self.apply_normalize
        )
        normalize_check.grid(row=1, column=0, sticky=tk.W, pady=2)

        # Action buttons
        button_frame = ttk.Frame(main_frame)
        button_frame.grid(row=4, column=0, columnspan=3, pady=10)

        self.transcribe_btn = ttk.Button(
            button_frame,
            text="Transcribe Audio",
            command=self.start_transcription,
            style="Accent.TButton"
        )
        self.transcribe_btn.grid(row=0, column=0, padx=5)

        self.stop_btn = ttk.Button(
            button_frame,
            text="Stop",
            command=self.stop_transcription,
            state="disabled"
        )
        self.stop_btn.grid(row=0, column=1, padx=5)

        # Progress bar
        self.progress_var = tk.DoubleVar()
        self.progress_bar = ttk.Progressbar(
            main_frame,
            mode='indeterminate',
            variable=self.progress_var
        )
        self.progress_bar.grid(row=5, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=5)

        # Status label
        self.status_label = ttk.Label(main_frame, text="Ready", foreground="green")
        self.status_label.grid(row=5, column=0, columnspan=3, sticky=tk.W, pady=(25, 0))

        # Results section
        results_frame = ttk.LabelFrame(main_frame, text="Transcription Result", padding="10")
        results_frame.grid(row=6, column=0, columnspan=3, sticky=(tk.W, tk.E, tk.N, tk.S), pady=5)
        results_frame.columnconfigure(0, weight=1)
        results_frame.rowconfigure(0, weight=1)

        self.result_text = scrolledtext.ScrolledText(
            results_frame,
            wrap=tk.WORD,
            width=80,
            height=15,
            font=("Courier", 10)
        )
        self.result_text.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))

        # Export buttons
        export_frame = ttk.Frame(main_frame)
        export_frame.grid(row=7, column=0, columnspan=3, pady=5)

        ttk.Button(export_frame, text="Save as TXT", command=self.export_txt).grid(row=0, column=0, padx=5)
        ttk.Button(export_frame, text="Save as SRT", command=self.export_srt).grid(row=0, column=1, padx=5)
        ttk.Button(export_frame, text="Clear", command=self.clear_results).grid(row=0, column=2, padx=5)

    def browse_file(self):
        """Open file dialog to select audio file"""
        file_types = [
            ("Audio Files", "*.mp3 *.wav *.m4a *.flac *.ogg *.aac *.wma *.opus"),
            ("All Files", "*.*")
        ]
        filename = filedialog.askopenfilename(
            title="Select Audio File",
            filetypes=file_types
        )
        if filename:
            self.audio_file_path.set(filename)
            self.update_status(f"Selected: {Path(filename).name}", "blue")

    def update_status(self, message, color="black"):
        """Update status label"""
        self.status_label.config(text=message, foreground=color)
        self.root.update_idletasks()

    def get_model_key(self):
        """Get the model key from the selected model display name"""
        selected = self.selected_model.get()
        for key, value in self.MODELS.items():
            if value == selected:
                return key
        return "base"

    def load_model(self, model_name):
        """Load Whisper model"""
        try:
            self.update_status(f"Loading {model_name} model...", "orange")
            device = "cuda" if torch.cuda.is_available() else "cpu"
            self.model = whisper.load_model(model_name, device=device)
            return True
        except Exception as e:
            messagebox.showerror("Error", f"Failed to load model: {str(e)}")
            return False

    def preprocess_audio(self, audio_path):
        """Apply audio filters if selected"""
        try:
            if not (self.apply_noise_reduction.get() or self.apply_normalize.get()):
                return audio_path

            self.update_status("Applying audio filters...", "orange")

            # Load audio
            data, samplerate = sf.read(audio_path)

            # Convert stereo to mono if needed
            if len(data.shape) > 1:
                data = np.mean(data, axis=1)

            # Apply noise reduction
            if self.apply_noise_reduction.get():
                self.update_status("Reducing noise...", "orange")
                data = nr.reduce_noise(y=data, sr=samplerate)

            # Normalize audio
            if self.apply_normalize.get():
                self.update_status("Normalizing audio...", "orange")
                data = data / np.max(np.abs(data))

            # Save processed audio
            processed_path = audio_path + "_processed.wav"
            sf.write(processed_path, data, samplerate)

            return processed_path

        except Exception as e:
            self.update_status(f"Filter error: {str(e)}", "red")
            return audio_path

    def transcribe_audio(self):
        """Perform the transcription"""
        try:
            # Validate file selection
            audio_path = self.audio_file_path.get()
            if not audio_path or not os.path.exists(audio_path):
                messagebox.showerror("Error", "Please select a valid audio file")
                return

            # Disable buttons
            self.transcribe_btn.config(state="disabled")
            self.stop_btn.config(state="normal")
            self.progress_bar.start(10)
            self.is_transcribing = True

            # Load model
            model_name = self.get_model_key()
            if not self.model or self.model != model_name:
                if not self.load_model(model_name):
                    return

            # Preprocess audio
            processed_path = self.preprocess_audio(audio_path)

            # Get language setting
            lang_name = self.selected_language.get()
            lang_code = self.LANGUAGES[lang_name]

            # Transcribe
            self.update_status("Transcribing audio... This may take a while.", "orange")

            if lang_code == "auto":
                result = self.model.transcribe(processed_path, fp16=False)
                detected_lang = result.get("language", "unknown")
                self.update_status(f"Detected language: {detected_lang}", "blue")
            else:
                result = self.model.transcribe(processed_path, language=lang_code, fp16=False)

            # Display results
            self.transcription_text = result["text"]
            self.result_text.delete(1.0, tk.END)
            self.result_text.insert(1.0, self.transcription_text)

            # Store segments for SRT export
            self.segments = result.get("segments", [])

            # Clean up processed file
            if processed_path != audio_path and os.path.exists(processed_path):
                os.remove(processed_path)

            self.update_status("Transcription completed successfully!", "green")

        except Exception as e:
            messagebox.showerror("Error", f"Transcription failed: {str(e)}")
            self.update_status("Transcription failed", "red")
        finally:
            self.is_transcribing = False
            self.transcribe_btn.config(state="normal")
            self.stop_btn.config(state="disabled")
            self.progress_bar.stop()

    def start_transcription(self):
        """Start transcription in a separate thread"""
        thread = threading.Thread(target=self.transcribe_audio, daemon=True)
        thread.start()

    def stop_transcription(self):
        """Stop the transcription process"""
        self.is_transcribing = False
        self.update_status("Stopping transcription...", "orange")

    def export_txt(self):
        """Export transcription as plain text"""
        if not self.transcription_text:
            messagebox.showwarning("Warning", "No transcription to export")
            return

        file_path = filedialog.asksaveasfilename(
            defaultextension=".txt",
            filetypes=[("Text Files", "*.txt"), ("All Files", "*.*")]
        )

        if file_path:
            try:
                with open(file_path, "w", encoding="utf-8") as f:
                    f.write(self.transcription_text)
                messagebox.showinfo("Success", f"Transcription saved to {file_path}")
            except Exception as e:
                messagebox.showerror("Error", f"Failed to save file: {str(e)}")

    def export_srt(self):
        """Export transcription as SRT subtitle file"""
        if not hasattr(self, 'segments') or not self.segments:
            messagebox.showwarning("Warning", "No transcription segments available for SRT export")
            return

        file_path = filedialog.asksaveasfilename(
            defaultextension=".srt",
            filetypes=[("SRT Subtitle Files", "*.srt"), ("All Files", "*.*")]
        )

        if file_path:
            try:
                with open(file_path, "w", encoding="utf-8") as f:
                    for i, segment in enumerate(self.segments, start=1):
                        start_time = self.format_timestamp(segment['start'])
                        end_time = self.format_timestamp(segment['end'])
                        text = segment['text'].strip()

                        f.write(f"{i}\n")
                        f.write(f"{start_time} --> {end_time}\n")
                        f.write(f"{text}\n\n")

                messagebox.showinfo("Success", f"SRT file saved to {file_path}")
            except Exception as e:
                messagebox.showerror("Error", f"Failed to save SRT file: {str(e)}")

    def format_timestamp(self, seconds):
        """Format seconds to SRT timestamp format (HH:MM:SS,mmm)"""
        td = timedelta(seconds=seconds)
        hours = td.seconds // 3600
        minutes = (td.seconds % 3600) // 60
        secs = td.seconds % 60
        millis = td.microseconds // 1000
        return f"{hours:02d}:{minutes:02d}:{secs:02d},{millis:03d}"

    def clear_results(self):
        """Clear the transcription results"""
        self.result_text.delete(1.0, tk.END)
        self.transcription_text = ""
        self.update_status("Ready", "green")


def main():
    """Main entry point"""
    root = tk.Tk()
    app = AudioToTextApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
