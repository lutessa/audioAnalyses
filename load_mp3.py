from pydub import AudioSegment

audio = AudioSegment.from_wav("")

# increase volume by 6db
audio = audio + 6

#repeate
audio = audio * 2


#fade_out
audio = audio.fade_in(2000)

audio.export("asf.mp3", format="mp3")

audio2 = AudioSegment.from_mp3("asf.mp3")

