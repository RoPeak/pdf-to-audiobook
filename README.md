# PDF-to-Audiobook

A Python GUI application for converting PDF documents and text files into audio format using text-to-speech technology. Features a simple Tkinter-based interface for easy file selection and conversion.

## Status

**Project Status: In Development**

This project is currently in early development stages. Core file selection functionality is implemented, but audio conversion features are still being added.

### Current Features

- GUI file browser
- GUI file browser
- GUI file browser
- GUI file browser
- PDF file type detection
- Text file type detection
- Logging system

### Planned Features

- PDF text extraction
- Text-to-speech conversion
- Audio file export (MP3/WAV)
- Voice selection
- Reading speed control
- Chapter detection and splitting
- Progress tracking
- Batch conversion support

## Project Structure

```
PDF-to-Audiobook/
├── src/
│   ├── main.py         # Application entry point and GUI
│   ├── log.py          # Logging utilities
│   ├── tts.py          # Text-to-speech engine (planned)
│   └── txtHandler.py   # Text extraction (planned)
├── logs/               # Application logs (generated)
├── rsc/                # Resources and assets
├── requirements.txt    # Python dependencies
└── README.md
```

## Requirements

### Python Version

- Python 3.10 or higher (uses `match` statement)

### Dependencies

Install required packages:

```bash
pip install -r requirements.txt
```

**Required packages:**

- `tkinter` - GUI framework (usually included with Python)
- `PyPDF2` or `pdfplumber` - PDF text extraction (to be added)
- `pyttsx3` or `gTTS` - Text-to-speech engine (to be added)
- `pygame` or `pydub` - Audio playback (optional)

## Installation

1. Clone or download this repository
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Run the application:
   ```bash
   python src/main.py
   ```

## Usage

### Current Functionality

1. Launch the application
2. Click "Open a File" button
3. Select a PDF or TXT file
4. File type will be detected and logged

### Planned Workflow

1. **Select File**: Browse and select PDF or TXT file
2. **Configure Settings**:
   - Choose voice (male/female, language)
   - Adjust reading speed
   - Select output format
3. **Convert**: Process file and generate audiobook
4. **Save**: Export audio file to desired location

## Technical Details

### Text Extraction

**PDF Files:**

```python
# Planned implementation with PyPDF2
import PyPDF2

def extract_text_from_pdf(pdf_path):
    text = ""
    with open(pdf_path, 'rb') as file:
        reader = PyPDF2.PdfReader(file)
        for page in reader.pages:
            text += page.extract_text()
    return text
```

**Text Files:**

```python
def extract_text_from_txt(txt_path):
    with open(txt_path, 'r', encoding='utf-8') as file:
        return file.read()
```

### Text-to-Speech Conversion

**Option 1: pyttsx3 (Offline)**

- Pros: Works offline, fast processing
- Cons: Limited voice quality

**Option 2: gTTS (Google Text-to-Speech)**

- Pros: High-quality voices, many languages
- Cons: Requires internet connection

```python
# Example with pyttsx3
import pyttsx3

def convert_to_speech(text, output_file):
    engine = pyttsx3.init()
    engine.save_to_file(text, output_file)
    engine.runAndWait()
```

### Logging System

The application uses a custom logger to track:

- GUI initialisation
- File selection events
- Conversion progress
- Errors and warnings

Logs are stored in the `logs/` directory.

## Architecture

```
┌─────────────┐
│   GUI       │  (main.py)
│  (Tkinter)  │
└──────┬──────┘
       │
       ├─────► File Selection
       │
       ├─────► Text Extraction
       │       (PDF/TXT Handler)
       │
       ├─────► TTS Engine
       │       (pyttsx3/gTTS)
       │
       └─────► Audio Output
               (MP3/WAV file)
```

## Configuration

Future configuration options will include:

```python
# config.py (planned)
TTS_ENGINE = "pyttsx3"  # or "gtts"
VOICE_ID = "english-us"
SPEECH_RATE = 150  # words per minute
VOLUME = 0.9
OUTPUT_FORMAT = "mp3"  # or "wav"
```

## Supported File Formats

### Input

- `.pdf` - PDF documents
- `.txt` - Plain text files
- `.epub` (planned)
- `.docx` (planned)

### Output

- `.mp3` - Compressed audio (planned)
- `.wav` - Uncompressed audio (planned)
- `.m4b` - Audiobook format (planned)

## Known Issues

- Project is in early development
- PDF text extraction not yet implemented
- TTS conversion not yet implemented
- No audio output functionality

## Development Roadmap

### Phase 1: Core Functionality ✅

- [x] Basic GUI
- [x] File selection
- [x] Logging system

### Phase 2: Text Extraction (In Progress)

- [ ] PDF text extraction with PyPDF2/pdfplumber
- [ ] Handle different PDF encodings
- [ ] Extract text while preserving structure
- [ ] Clean and normalise extracted text

### Phase 3: TTS Integration

- [ ] Implement pyttsx3 engine
- [ ] Add gTTS as alternative
- [ ] Voice selection UI
- [ ] Speed and volume controls

### Phase 4: Audio Export

- [ ] Save as MP3/WAV
- [ ] Add metadata (title, author, etc.)
- [ ] Chapter markers support

### Phase 5: Enhanced Features

- [ ] Batch processing
- [ ] Resume interrupted conversions
- [ ] Preview functionality
- [ ] Advanced voice customisation

## Contributing

This is a personal project, but suggestions and improvements are welcome!

To contribute:

1. Review the TODO.txt file (if present) for pending tasks
2. Test PDF extraction with various file types
3. Compare TTS engine quality and performance
4. Suggest UI/UX improvements

## Troubleshooting

### Common Issues

**"No module named 'tkinter'"**

```bash
# Ubuntu/Debian
sudo apt-get install python3-tk

# macOS
brew install python-tk
```

**PDF extraction fails**

- Ensure PDF is not password-protected
- Try alternative libraries (pdfplumber vs PyPDF2)
- Some PDFs may be image-based (requires OCR)

**No audio output**

- Check that TTS engine is properly installed
- Verify audio drivers are working
- Try different output format

## References

- [PyPDF2 Documentation](https://pypdf2.readthedocs.io/)
- [pyttsx3 Documentation](https://pyttsx3.readthedocs.io/)
- [gTTS Documentation](https://gtts.readthedocs.io/)
- [Tkinter Tutorial](https://docs.python.org/3/library/tkinter.html)

## License

This is a personal educational project.
