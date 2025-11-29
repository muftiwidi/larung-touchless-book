import sounddevice as sd
import soundfile as sf

class Audio:
    def play(self, file_path: str):
        data, samplerate = sf.read(file_path)
        sd.play(data, samplerate)
