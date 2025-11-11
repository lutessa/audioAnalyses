import wave 
import matplotlib.pyplot as plt
import numpy as np

# Audio signal parameters
# - number of channels
# - sample width
# - framerate/sample_rate: 44,1k Hz
# - number of frames
# - values of a frame



#wb to write
#set params
sound = wave.open("c1.wav","rb")

print("N channels ",sound.getnchannels())
print("N frames ",sound.getnframes())
print("Frame rate ", sound.getframerate())
print("width " ,sound.getsampwidth())
print("params", sound.getparams())

t_audio = sound.getnframes()/sound.getframerate()

print(t_audio)

frames = sound.readframes(-1)
print(type(frames), type(frames[0]))

signal_array = np.frombuffer(frames, dtype=np.int32)
times = np.linspace(0, t_audio, num=sound.getnframes())

plt.figure(figsize=(15,5))
plt.plot(times,signal_array)
plt.ylabel("Signal wave")
plt.xlabel("Time(s)")
plt.xlim(0,t_audio)
plt.show()
sound.close()

