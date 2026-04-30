from google import genai
from moviepy import VideoFileClip, AudioFileClip, TextClip, CompositeVideoClip
import pyttsx3
import datetime

# -----------------------------
# CONFIG
# -----------------------------

import datetime

timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")

video_file = f"short_{timestamp}.mp4"
audio_file = f"voice_{timestamp}.wav"

API_KEY = "AIzaSyDjLkoJSOXSoqwK2NNacGYhPkTzHLsvCXk"

# Gemini client
client = genai.Client(api_key=API_KEY)

# -----------------------------
# STEP 1 — Generate Script
# -----------------------------

prompt = prompt = """
Create a viral YouTube Shorts narration.

Rules:
- Only narration text
- No scene descriptions
- No stage directions
- Maximum 20 words
- 2 sentences maximum
- Curiosity hook in first sentence

Example output:
Most people don't know this.

Your brain deletes memories every night.
"""

response = client.models.generate_content(
    model="gemini-2.5-flash-lite",
    contents=prompt
)

script = response.text.strip()

print("\nGenerated Script:\n")
print(script)

# -----------------------------
# STEP 2 — Text To Speech
# -----------------------------
engine = pyttsx3.init()
engine.save_to_file(script, "audio_file")
engine.runAndWait()

print("Voice generated")


# -----------------------------
# STEP 3 — Load Background Video
# -----------------------------

video = VideoFileClip("background.mp4")

audio = AudioFileClip(audio_file)

# 🔥 Match video duration to audio
video = video.subclipped(0, audio.duration)
video = video.with_audio(audio)

# -----------------------------
# STEP 4 — Add Audio
# -----------------------------

audio = AudioFileClip("audio_file")

video = video.with_audio(audio.with_duration(video.duration))

# -----------------------------
# STEP 5 — Add Text Overlay
# -----------------------------

txt = TextClip(
    text=script,
    font="C:/Windows/Fonts/Arial.ttf",
    font_size=70,
    color="white",
    method="caption",
    size=(900, None)
)

#txt = txt.with_position("center").with_duration(video.duration)
txt = txt.with_position("center").with_duration(audio.duration)
txt = txt.with_audio(None)
# 🚨 Ensure text clip has NO audio (fixes your error)
#txt = txt.with_audio(None)

# -----------------------------
# STEP 6 — Combine Video + Text
# -----------------------------

final_video = CompositeVideoClip([video, txt])

# -----------------------------
# STEP 7 — Export Video
# -----------------------------

final_video.write_videofile(
    video_file,
    fps=30,
    codec="libx264",
    audio_codec="aac"
)

print(f"\nShort video created: {video_file}")