import simpleaudio as sa

file = "c3.wav"


wave_obj = sa.WaveObject.from_wave_file(file)
play_obj = wave_obj.play()