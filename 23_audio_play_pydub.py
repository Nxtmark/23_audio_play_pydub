from pydub import AudioSegment
from pydub.playback import play
s=AudioSegment.silent(duration=500)
s.export('silence.wav',format='wav')
print('exported silence.wav')