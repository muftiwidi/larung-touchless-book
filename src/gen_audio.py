import math, wave, struct, os

def generate_wav(path: str, freq: float, duration: float = 2.0, rate: int = 44100, volume: float = 0.3):
    samples = int(rate * duration)
    dir_name = os.path.dirname(path)
    if dir_name:
        os.makedirs(dir_name, exist_ok=True)
    with wave.open(path, 'w') as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(rate)
        for i in range(samples):
            t = i / float(rate)
            val = int(volume * 32767 * math.sin(2 * math.pi * freq * t))
            wf.writeframes(struct.pack('<h', val))

if __name__ == '__main__':
    outdir = os.path.join('content', 'pages')
    generate_wav(os.path.join(outdir, '01_page.wav'), 440)
    generate_wav(os.path.join(outdir, '02_page.wav'), 660)
    print('Generated WAV placeholders in', outdir)
