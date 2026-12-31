# small-tts-hy · Փոքր ձայն

Tiny offline neural speech synthesis for Eastern Armenian. [Русский](README.ru.md) · [Listen to the demo](examples/demo-hy.wav)

![alt text]({55377494-0745-4792-9FE3-B22ED3DA07A6}.png)

> Բարև, Հովհաննե՛ս։ Ինչպե՞ս ես։ Ես խոսում եմ հայերեն։ Բարի լույս, Երևա՛ն։

Download **index.html** and open it locally in a modern browser. Use the Armenian keyboard under the editor or paste Armenian text. Click **Озвучить** (synthesize) or press Ctrl/Cmd + Enter. The player supports seeking and WAV export. The Russian-language interface includes speed and pitch sliders. No installation, remote calls or system voices required. The same file can be hosted on GitHub Pages.

Alternatively, copy just **small_hy.py** (Python 3.9+, UTF-8, standard library only):

```sh
python3 small_hy.py 'Բարև աշխարհ։' hello.wav
```

```python
import small_hy as hy
hy.save('Բարի լույս, Երևա՛ն։', 'morning.wav', speed=0.95, pitch=1.05)
raw_pcm = hy.speak('Ինչպե՞ս ես։')  # 16 kHz, mono, signed 16-bit little-endian
```

The two networks contain 17,264 weights in total, quantized to int8 in both runtimes. One estimates timing and pitch (121 → 16 → 2); the other predicts 39 spectral bands and voicing every 5 ms (161 → 64 → 48 → 40). A minimum-phase filter shapes excitation pulses and noise. The initial prototype was trained on 580 synthetic utterances, about 27 minutes. See [training and credits](dev/TRAINING.md).

**Limitations:** Robotic experimental voice. No native-speaker accuracy evaluation. Pronunciation, especially implicit schwas, consonant clusters, stress, names and intonation, can be wrong. Armenian `՞` triggers a phrase-final rise, not precise word-level prosody. Latin and Cyrillic letters are skipped. Digits are read individually. Write numbers as words for natural phrasing. This is not a Western Armenian voice.
