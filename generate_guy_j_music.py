#!/usr/bin/env python3
"""
Generate Guy J-inspired progressive house music using ElevenLabs Music API
Guy J is known for: deep melodic progressive house, emotional atmospheric soundscapes,
hypnotic progressions, 130-150 BPM, journey-like immersive experiences
"""

import os
from dotenv import load_dotenv
from elevenlabs.client import ElevenLabs

# Load environment variables
load_dotenv()

# Initialize ElevenLabs client
elevenlabs = ElevenLabs(
    api_key=os.getenv("11_key"),
)

# Enhanced prompt with more characteristics and epic 8-minute journey
# Capturing signature sound: melodic progressive house with emotional depth and massive buildup
prompt = """Create an epic 8-minute deep melodic progressive house track at 135 BPM featuring hypnotic atmospheric synthesizer pads with lush ethereal textures, a deep rolling bassline with melodic progression and sub-bass frequencies, and emotional melancholic melodies that build gradually over time. Include layered arpeggiated synths creating a journey-like progression, spacious reverb and delay for an immersive cinematic atmosphere, warm analog-style synth textures, subtle white noise risers, and carefully filtered breakdowns. The track should feature a massive epic buildup starting around the 4-minute mark with increasing tension, rising synth layers, dramatic filter sweeps, building percussion intensity, and euphoric melodic peaks. Include organic drum grooves with crisp hi-hats and deep kick drums, evolving pad progressions that shift harmonically, micro-rhythmic variations in the percussion, haunting melodic motifs that repeat and transform, sophisticated use of sidechain compression for groove, atmospheric field recordings and textural elements, subtle chord progressions with emotional depth, dynamic automation and movement throughout all 8 minutes, moments of stripped-back minimalism contrasting with lush full sections, warm vintage-style compression and saturation, psychedelic trance influences in the hypnotic elements, and carefully crafted transitions between sections. The overall vibe should be deeply introspective, emotional, hypnotic, and transformative with dark moody undertones, moments of uplifting euphoric beauty, and an immersive sonic landscape perfect for a transcendent late-night dancefloor journey or deep meditative listening experience."""

print("🎵 Generating 5-minute epic progressive house journey...")
print("⏱️  This may take a few moments...")
print(f"📝 Prompt: {prompt[:100]}...")

try:
    # Generate music using the detailed composition endpoint
    track_details = elevenlabs.music.compose_detailed(
        prompt=prompt,
        music_length_ms=300000,  # 5 minutes (300 seconds) - API maximum
    )

    # Save the audio to a file
    output_filename = "guy_j_inspired_5min_epic.mp3"

    with open(output_filename, "wb") as f:
        f.write(track_details.audio)

    print(f"\n✅ Track generated successfully!")
    print(f"📁 Saved to: {output_filename}")
    print(f"\n🎼 Composition Details:")
    print(f"   Filename: {track_details.filename}")

    if hasattr(track_details, 'json') and track_details.json:
        print(f"   Metadata: {track_details.json}")

    print("\n🎧 Your Guy J-inspired progressive house track is ready!")
    print("   Expect deep melodic vibes, atmospheric pads, and hypnotic grooves.")

except Exception as e:
    print(f"❌ Error generating music: {e}")
    print("\nTroubleshooting tips:")
    print("1. Make sure your API key is valid")
    print("2. Check your ElevenLabs account has music generation credits")
    print("3. Ensure you have internet connectivity")
