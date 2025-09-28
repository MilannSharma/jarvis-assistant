# Jarvis Voice Assistant

Jarvis is a Python-based voice-controlled personal assistant inspired by JARVIS from Iron Man. It uses speech recognition to listen for commands and text-to-speech to respond. Jarvis can play music, open websites and applications, tell the time/date, search Wikipedia, provide system info, perform basic calculations, adjust volume, and tell jokes.

## Features
- **Wake Word**: Say "Jarvis" to activate.
- **Music Playback**: Play songs from a predefined library or search on YouTube.
- **Web & App Opening**: Open popular websites (YouTube, Google, Facebook, Instagram, WhatsApp Web) or apps (Notepad, Calculator).
- **Time & Date**: Ask for current time or date.
- **Entertainment**: Tell jokes.
- **Information Search**: Search Wikipedia for quick summaries.
- **System Monitoring**: Get CPU and memory usage.
- **Calculator**: Perform simple math calculations.
- **Volume Control**: Set system volume (Windows only).
- **Exit**: Say "stop" or "exit" to quit.

## Installation

1. **Clone or Download the Project**:
   - Download the files to a folder (e.g., `jarvis-assistant`).

2. **Install Dependencies**:
   - Ensure Python 3.8+ is installed.
   - Run:
     ```
     pip install -r requirements.txt
     ```
   - Note: PyAudio may require additional setup on Windows (install Microsoft Visual C++ Build Tools if needed).

3. **WebDriver Setup** (for YouTube playback):
   - Download `msedgedriver.exe` from [Microsoft Edge WebDriver](https://developer.microsoft.com/en-us/microsoft-edge/tools/webdriver/) and place it in the project directory.
   - Ensure it matches your Edge browser version.

4. **Microphone Setup**:
   - Ensure your microphone is connected and works with Python's speech recognition.

## Usage

1. **Run the Assistant**:
   ```
   python jarviis.py
   ```

2. **Activate**:
   - Say "Jarvis" to wake it up.

3. **Commands** (after wake word):
   - "Play [song name]" (e.g., "Play kesariya" or "Play shape of you").
   - "Open [site/app]" (e.g., "Open YouTube", "Open Notepad").
   - "What time is it?" or "Time".
   - "What date is it?" or "Date".
   - "Tell a joke" or "Joke".
   - "Search [topic]" or "Wikipedia [topic]" (e.g., "Search Python programming").
   - "System info".
   - "Calculate [expression]" (e.g., "Calculate 2 + 2 * 3").
   - "Set volume to [0-100]" (e.g., "Set volume to 50").
   - "Stop" or "Exit" to quit.

## Music Library
The `musiclibrary.py` file contains a dictionary of songs with direct YouTube links. If a song isn't in the library, Jarvis searches YouTube. You can add more songs by editing the file.

## Limitations
- Speech recognition accuracy depends on microphone quality and background noise.
- YouTube playback uses Selenium with Edge; ensure Edge is installed.
- Volume control is Windows-specific (uses pycaw).
- Wikipedia searches are basic; no API key needed.
- Calculator uses `eval()` – use simple expressions only for safety.

## Troubleshooting
- **No audio input**: Check microphone permissions and PyAudio installation.
- **Selenium errors**: Verify msedgedriver.exe path and Edge version.
- **Import errors**: Run `pip install -r requirements.txt` again.
- **Recognition fails**: Speak clearly; adjust ambient noise in code if needed.

## Contributing
Feel free to fork and add features! Pull requests welcome.

## License
MIT License – see LICENSE file (or create one if needed).
