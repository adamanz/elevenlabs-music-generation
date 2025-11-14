# ElevenLabs Music Generation - Progressive House

Generate deep melodic progressive house music inspired by artists like Guy J using the ElevenLabs Music API.

## Features

- 🎵 Generate up to 5-minute progressive house tracks
- 🎹 Customizable musical characteristics
- 🌊 Deep melodic soundscapes with epic buildups
- 🎧 Professional quality output
- ⚡ Easy-to-use Python script

## Musical Style

The generated tracks feature:
- Hypnotic atmospheric synthesizer pads
- Deep rolling basslines with melodic progression
- Layered arpeggiated synths
- Organic drum grooves at 135 BPM
- Epic buildups with dramatic tension
- Warm analog-style synth textures
- Psychedelic trance influences
- Immersive cinematic atmosphere

## Installation

1. Clone this repository:
```bash
git clone https://github.com/adamanz/elevenlabs-music-generation.git
cd elevenlabs-music-generation
```

2. Create a virtual environment:
```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install elevenlabs python-dotenv
```

4. Create a `.env` file with your ElevenLabs API key:
```
11_key=your_api_key_here
```

## Usage

Run the script to generate a 5-minute progressive house track:

```bash
python generate_guy_j_music.py
```

The generated track will be saved as `guy_j_inspired_5min_epic.mp3`.

## Requirements

- Python 3.7+
- ElevenLabs API key (with Music API access)
- Internet connection

## API Limitations

- Maximum track length: 5 minutes (300 seconds)
- Requires paid ElevenLabs plan with Music API access

## Generated Tracks

Example tracks generated:
- `guy_j_inspired_track.mp3` - 30-second demo
- `guy_j_inspired_5min_epic.mp3` - 5-minute epic journey

## License

MIT License

## Credits

Created using the [ElevenLabs Music API](https://elevenlabs.io/)
