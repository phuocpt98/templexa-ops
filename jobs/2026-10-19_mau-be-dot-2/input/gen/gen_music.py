# -*- coding: utf-8 -*-
import subprocess, math, struct, wave, os
SR = 22050
OUT = os.path.expanduser('~/workspace/templexa/ops/jobs/2026-10-19_mau-be-dot-2/input/gen')

def freq(n): return 440.0 * 2 ** ((n - 69) / 12)

def render(mel, bass, beat, path):
    total_beats = len(mel) + 4
    N = int(total_beats * beat * SR)
    mix = [0.0] * N
    def add(start_s, f, dur, vol):
        n = int(dur * SR); st = int(start_s * SR)
        for i in range(n):
            if st + i >= N: break
            tt = i / SR; env = math.exp(-tt * 6.0)
            v = (math.sin(2*math.pi*f*tt) + 0.35*math.sin(2*math.pi*2*f*tt)
                 + 0.15*math.sin(2*math.pi*3*f*tt) + 0.05*math.sin(2*math.pi*4.2*f*tt))
            mix[st+i] += v * env * vol * 0.35
    for k, m in enumerate(mel):
        if m: add(k*beat, freq(m), beat*2.4, 0.45)
    for k, b in enumerate(bass):
        s = k * 4 * beat
        if s < total_beats * beat: add(s, freq(b), 4*beat, 0.30)
    fade = int(2*SR)
    for i in range(fade):
        mix[N-fade+i] *= 1 - i/fade
    data = b''.join(struct.pack('<h', max(-32767, min(32767, int(v*32767)))) for v in mix)
    wavp = path + '.wav'
    with wave.open(wavp,'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(data)
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',wavp,'-codec:a','libmp3lame','-b:a','96k',path], check=True)
    os.remove(wavp); print(os.path.basename(path), os.path.getsize(path)//1024, 'KB')

CALM_MEL = [72,76,79,81,79,76,72,0, 77,81,84,81,84,81,77,0,
            72,76,79,81,84,81,79,76, 79,76,74,76,72,0,67,0]
render(CALM_MEL, [48,53,48,55,48,53,43,55], 0.42, os.path.join(OUT,'nhac-ru-em.mp3'))
HAPPY_MEL = [72,76,79,76,81,79,76,74, 72,76,79,76,84,81,79,76,
             72,76,79,84,81,84,81,79, 76,74,72,74,72,0,67,72]
render(HAPPY_MEL, [48,45,53,55,48,45,53,55], 0.34, os.path.join(OUT,'nhac-vui.mp3'))
