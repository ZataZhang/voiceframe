"""Build an offline timing preview and reusable effects stem from SCRIPT.md."""
import array
import json
import math
from pathlib import Path
import re
import sys
import wave

ROOT = Path(__file__).resolve().parent
RATE = 24000
SOUNDS = ('pulse', 'break', 'tension', 'click', 'impact', 'calm')


def read_beats(text):
    beats = []
    end = 0
    for part in re.split(r'^## Line [0-9]+\b', text, flags=re.M)[1:]:
        lines = part.splitlines()
        rows = [line for line in lines if line.startswith('镜头')]
        if not rows:
            continue
        if len(rows) != 1 or rows[0].count('|') != 4:
            raise ValueError('每段只写一行：镜头 | 秒数 | 音效 | 小标题 | 大字')
        _, seconds, sound, label, title = [s.strip() for s in rows[0].split('|')]
        duration = float(seconds)
        if sound not in SOUNDS or not 0.1 <= duration <= 120 or not label or not title:
            raise ValueError('检查时长（0.1 到 120 秒）、音效和标题：' + rows[0])
        caption = ''.join(s.strip() for s in lines if s.startswith('    '))
        end = round(end + duration, 5)
        beats.append(dict(end=end, sound=sound, label=label, title=title, caption=caption))
    if not beats:
        raise ValueError('SCRIPT.md 中缺少镜头行')
    return beats


def effect(sound, count):
    samples = array.array('h', [0]) * count

    def tone(start, width, freq, gain, sweep=0):
        offset = round(start * RATE)
        length = min(round(width * RATE), count - offset)
        for i in range(length):
            t = i / RATE
            phase = math.tau * (freq * t + sweep * (1 - math.exp(-32 * t)))
            env = min(1, i / 35, (length - i) / 120) * math.exp(-6 * t / width)
            samples[offset + i] += int(26000 * gain * env * math.sin(phase))

    if sound in ('pulse', 'tension'):
        stop = count / RATE * (0.77 if sound == 'tension' else 1)
        t = 0
        while t < stop:
            for delay, freq, gain in [(0, 67, .53), (.145, 89, .29)]:
                width = min(.31, stop - t - delay)
                if width > .015:
                    tone(t + delay, width, freq, gain, 1.6)
            t += .87 - (.47 * t / stop if sound == 'tension' else 0)
    elif sound == 'click':
        tone(0, .048, 1580, .48)
        tone(.037, .08, 613, .30)
    elif sound == 'break':
        for i in range(3):
            tone(i * .07, .048, 380 - 100 * i, .42, 3)
    elif sound == 'impact':
        tone(0, 1.24, 49, .63, 3.6)
        tone(0, .38, 98, .27, 6)
        tone(0, .056, 1430, .20)
    if sys.byteorder == 'big':
        samples.byteswap()
    return samples.tobytes()


def build(root):
    beats = read_beats((root / 'SCRIPT.md').read_text(encoding='utf-8'))
    page = (root / 'preview.template.html').read_text(encoding='utf-8')
    data = json.dumps(beats, ensure_ascii=False).replace('<', r'\u003c')
    with wave.open(str(root / 'suspense.wav'), 'wb') as audio:
        audio.setparams((1, 2, RATE, 0, 'NONE', ''))
        for beat in beats:
            audio.writeframes(effect(beat['sound'], round(beat['end'] * RATE) - audio.tell()))
    (root / 'preview.html').write_text(page.replace('__BEATS__', data), encoding='utf-8')
    print(f"{len(beats)} shots · {beats[-1]['end']:g}s · {root / 'preview.html'}")


if __name__ == '__main__':
    build(ROOT)
