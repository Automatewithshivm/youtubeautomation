from openai import OpenAI
from gtts import gTTS
from moviepy import VideoFileClip, AudioFileClip

# -----------------------------
# 1 Generate Fact Script
# -----------------------------

def generate_script():

  from openai import OpenAI

client = OpenAI()

import random

def generate_script():

    facts = [
        """Did you know this?
        Octopuses have three hearts.
        Two stop beating when they swim.""",

        """Most people don't realize this.
        Bananas are slightly radioactive.
        Because they contain potassium.""",

        """This sounds fake but it's real.
        Sharks existed before trees.
        They appeared 400 million years ago.""",

        """Here's something crazy.
        Honey never spoils.
        Jars found in Egyptian tombs are still edible."""
    ]

    script = random.choice(facts)

    print("Script:", script)

    return script
# -----------------------------
# 2 Text to Speech
# -----------------------------

def generate_voice(script):

    tts = gTTS(script)
    tts.save("voice.mp3")

    return "voice.mp3"


# -----------------------------
# 3 Create Video
# -----------------------------

def create_video():

    video = VideoFileClip("background.mp4").subclipped(0,10)
    audio = AudioFileClip("voice.mp3")

    final = video.with_audio(audio)

    final.write_videofile(
        "short.mp4",
        codec="libx264",
        audio_codec="aac",
        fps=30
    )


# -----------------------------
# MAIN
# -----------------------------

script = generate_script()

generate_voice(script)

create_video()

print("Short generated successfully!")