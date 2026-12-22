#!/usr/bin/env python3
"""Tạo toàn bộ nhạc có sẵn của trang bằng tổng hợp âm thanh (không dùng mẫu âm hay bản thu nào).

Cần: python3, numpy, ffmpeg.   Chạy: python3 tools/tao_nhac.py [ten-bai ...]
"""
import re, subprocess, sys
from pathlib import Path
import numpy as np

SR = 44100
OUT = Path(__file__).resolve().parent.parent / "public" / "nhac"
STEP = dict(C=0, D=2, E=4, F=5, G=7, A=9, B=11)


def midi(n):
	m = re.fullmatch(r"([A-G])([#b]?)(\d)", n)
	return STEP[m[1]] + {"#": 1, "b": -1, "": 0}[m[2]] + 12 * (int(m[3]) + 1)


def hz(m):
	return 440 * 2 ** ((m - 69) / 12)


def line(s):
	"""'E4:1 G4:.5 -:1' -> [(vị trí, độ dài, midi)]; '-' là lặng."""
	t, out = 0, []
	for tok in s.split():
		n, d = tok.split(":")
		d = float(d)
		if n != "-":
			out.append((t, d, midi(n)))
		t += d
	return out, t


# ---- nhạc cụ: mỗi hàm trả về một mảng mono ----
def fade(x, a=.004, r=.05):
	na, nr = max(1, int(a * SR)), min(len(x), int(r * SR))
	x[:na] *= np.linspace(0, 1, na)[:len(x)]
	x[-nr:] *= np.linspace(1, 0, nr)
	return x


def piano(m, d):
	f = hz(m)
	t = np.arange(int((d + 1.6) * SR)) / SR
	x = np.zeros_like(t)
	for k in range(1, 10):
		fk = f * k * np.sqrt(1 + .0004 * k * k)
		if fk > 9000:
			break
		x += np.sin(2 * np.pi * fk * t) * np.exp(-t * (.7 + f / 500 + .55 * k)) / k ** 1.5
	x *= np.where(t < d, 1, np.exp(-(t - d) * 4))
	return fade(x)


def rhodes(m, d):
	f = hz(m)
	t = np.arange(int((d + .6) * SR)) / SR
	x = np.sin(2 * np.pi * f * t + 1.1 * np.exp(-t * 5) * np.sin(2 * np.pi * f * t))
	x += .12 * np.sin(2 * np.pi * f * 7 * t) * np.exp(-t * 16)
	x *= np.exp(-t * 1.1) * (1 + .12 * np.sin(2 * np.pi * 4.6 * t))
	x *= np.where(t < d, 1, np.exp(-(t - d) * 9))
	return fade(x)


def pluck(m, d, bend=0):
	f = hz(m)
	t = np.arange(int((d + 1.8) * SR)) / SR
	vib = bend * .012 * np.sin(2 * np.pi * 5.5 * t) * np.clip((t - .15) * 5, 0, 1) * np.exp(-t * 1.2)
	ph = 2 * np.pi * f * np.cumsum(1 + vib) / SR
	x = np.zeros_like(t)
	for k in range(1, 22):
		if f * k > 11000:
			break
		x += np.sin(k * ph) * np.sin(np.pi * k * .13) / k * np.exp(-t * (1.1 + .32 * k + f / 900))
	return fade(x, .0015, .3) * 1.7


def box(m, d):
	f = hz(m)
	t = np.arange(int(2.6 * SR)) / SR
	x = np.sin(2 * np.pi * f * t) * np.exp(-t * 2)
	x += .35 * np.sin(2 * np.pi * f * 3.01 * t) * np.exp(-t * 6)
	x += .12 * np.sin(2 * np.pi * f * 6.3 * t) * np.exp(-t * 16)
	return fade(x, .001, .4)


def pad(m, d, bright=6):
	f = hz(m)
	t = np.arange(int((d + 1.2) * SR)) / SR
	x = np.zeros_like(t)
	for det in (-.0035, 0, .0035):
		for k in range(1, bright + 1):
			x += np.sin(2 * np.pi * f * (1 + det) * k * t + k * det * 900) / k ** 1.6
	return x * np.clip(t / .7, 0, 1) * np.clip((d + 1.2 - t) / 1.2, 0, 1) / 3


def bass(m, d):
	f = hz(m)
	t = np.arange(int((d + .1) * SR)) / SR
	x = sum(np.sin(2 * np.pi * f * k * t) / k ** 2 for k in range(1, 5))
	return fade(x * np.exp(-t * .9), .008, .09)


def lead(m, d):
	f = hz(m)
	t = np.arange(int((d + .25) * SR)) / SR
	ph = 2 * np.pi * f * t + .06 * np.sin(2 * np.pi * 5 * t) * np.clip(t * 3 - .6, 0, 1) * 3
	x = sum(np.sin(ph * k) / k ** 1.4 for k in (1, 2, 3, 4, 5))
	return fade(x * (.55 + .45 * np.exp(-t * 3)), .015, .25)


RNG = np.random.default_rng(22)


def kick():
	t = np.arange(int(.32 * SR)) / SR
	return fade(np.sin(2 * np.pi * (48 * t + 5 * (1 - np.exp(-t * 32)))) * np.exp(-t * 11), .002)


def noise_hit(sec, decay, tone=0):
	t = np.arange(int(sec * SR)) / SR
	n = np.diff(RNG.standard_normal(len(t) + 1)) * .5
	return fade((n + tone * np.sin(2 * np.pi * 190 * t)) * np.exp(-t * decay), .001, .02)


def lowpass(x, fc):
	size = 2 ** int(np.ceil(np.log2(len(x))))
	F = np.fft.rfft(x, size)
	f = np.fft.rfftfreq(size, 1 / SR)
	return np.fft.irfft(F / (1 + (f / fc) ** 2), size)[:len(x)]


class Song:
	def __init__(self, bpm, beats, tail=4):
		self.b = 60 / bpm
		self.n = int((beats * self.b + tail) * SR)
		self.dry = np.zeros((2, self.n))
		self.wet = np.zeros((2, self.n))

	def add(self, x, beat, vol, pan=0, send=.3):
		i = max(0, int(beat * self.b * SR))
		x = x[:self.n - i] * vol
		g = np.cos((pan + 1) * np.pi / 4), np.sin((pan + 1) * np.pi / 4)
		for c in (0, 1):
			self.dry[c, i:i + len(x)] += x * g[c]
			self.wet[c, i:i + len(x)] += x * g[c] * send

	def play(self, inst, notes, at=0, vol=.3, pan=0, send=.3, up=0, human=.012, **kw):
		if isinstance(notes, str):
			notes = line(notes)[0]
		for t, d, m in notes:
			v = vol * (1 + RNG.uniform(-.1, .1))
			self.add(inst(m + up, d * self.b, **kw), at + t + RNG.uniform(0, human), v, pan, send)

	def save(self, name, title, room=2.2, tone=9000, artist="Góc nhạc của tôi", rate="128k"):
		n = int(room * SR)
		t = np.arange(n) / SR
		size = 2 ** int(np.ceil(np.log2(self.n + n)))
		mix = np.empty((2, self.n))
		for c in (0, 1):
			ir = lowpass(RNG.standard_normal(n) * np.exp(-t * 6.9 / room), 3500)
			ir /= np.sqrt((ir ** 2).sum())
			rev = np.fft.irfft(np.fft.rfft(self.wet[c], size) * np.fft.rfft(ir, size), size)[:self.n]
			mix[c] = lowpass(self.dry[c] + rev, tone)
		k = int(3 * SR)
		mix[:, -k:] *= np.linspace(1, 0, k) ** 1.5
		mix = np.tanh(mix / np.percentile(np.abs(mix), 99.7) * .75) * .88
		pcm = (mix.T * 32767).astype("<i2").tobytes()
		subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "s16le", "-ar", str(SR), "-ac", "2",
			"-i", "-", "-af", "loudnorm=I=-16:TP=-1.5", "-ar", str(SR), "-b:a", rate,
			"-metadata", f"title={title}", "-metadata", f"artist={artist}",
			"-metadata", "copyright=CC0 1.0", str(OUT / f"{name}.mp3")], input=pcm, check=True)
		print(name, round(self.n / SR))


def chord(s):
	return [midi(x) for x in s.split()]


# ---- sáng tác riêng ----
def hien_nha_chieu_mua():
	bars = 36
	s = Song(74, bars * 4)
	ch = ["F3 A3 C4 E4", "E3 G3 B3 D4", "D3 F3 A3 C4", "G3 B3 D4 F4"]
	low = ["F2", "E2", "D2", "G2"]
	mel = ["A4:1.5 C5:.5 E5:1 D5:1 B4:2 G4:1 -:1 A4:1.5 F4:.5 A4:1 C5:1 B4:3 -:1",
		"E5:1 D5:.5 C5:1.5 A4:1 G4:1.5 B4:.5 D5:2 C5:1 A4:.5 F4:1.5 E4:1 D4:2.5 -:1.5",
		"-:1 A4:.5 C5:.5 G5:1.5 E5:.5 D5:2 B4:2 -:1 F4:.5 A4:.5 E5:1.5 C5:.5 D5:3 -:1"]
	for b in range(bars):
		i = b % 4
		for j, m in enumerate(chord(ch[i])):
			s.add(rhodes(m, 2.3 * s.b), b * 4 + j * .03, .17, -.25 + j * .15, .3)
			s.add(rhodes(m, .8 * s.b), b * 4 + 2.55, .11, -.25 + j * .15, .3)
		if b >= 4:
			s.play(bass, f"{low[i]}:1.5 -:1 {low[i]}:1.3", b * 4, .34, send=.02)
		if 4 <= b < 34 and b not in (19, 20):
			for k in (0, 2.5):
				s.add(kick(), b * 4 + k, .55, 0, .02)
			for k in (1, 3):
				s.add(noise_hit(.2, 26, .4), b * 4 + k + .02, .2, .05, .25)
			for k in range(8):
				s.add(noise_hit(.06, 80), b * 4 + k / 2 + (.09 if k % 2 else 0), .06 + .03 * (k % 2), .35, .05)
	for r, k in ((8, 0), (12, 1), (16, 0), (20, 2), (24, 1), (28, 0), (32, 2)):
		s.play(rhodes, mel[k], r * 4, .27, .15, .5)
	rain = lowpass(RNG.standard_normal(s.n), 1800) * .03
	s.dry += rain * (1 + .25 * np.sin(np.arange(s.n) / SR * .4))
	for _ in range(int(s.n / SR * 7)):
		s.add(noise_hit(.02, 300), RNG.uniform(0, s.n / SR / s.b - .1), RNG.uniform(.01, .06), RNG.uniform(-.9, .9), .5)
	s.save("hien-nha-chieu-mua", "Hiên nhà chiều mưa", 1.8, 5200)


def ngon_den_khuya():
	s = Song(63, 40 * 3, 5)
	ch = ["A2 E3 C4", "F2 C3 A3", "C3 G3 E4", "G2 D3 B3", "D3 A3 F4", "A2 E3 C4", "E3 G#3 D4", "A2 E3 C4"]
	a = "E5:2 C5:1 D5:1 C5:1 A4:1 G4:2 E4:1 B4:3 F5:2 D5:1 E5:1 C5:1 A4:1 B4:2 G#4:1 A4:3"
	b = "A5:2 E5:1 F5:1 E5:1 C5:1 G5:2 E5:1 D5:3 F5:1 A5:1 F5:1 E5:2 C5:1 D5:1 C5:1 B4:1 A4:3"
	for r in range(5):
		for i, c in enumerate(ch):
			lo, mi, hi = chord(c)
			at = (r * 8 + i) * 3
			s.play(piano, [(0, 3, lo), (1, 2, mi), (1.5, 1.5, hi), (2, 1, mi + 12 if r in (2, 3) else hi - 0)], at, .2, -.2, .4)
		if r:
			s.play(piano, b if r in (2, 3) else a, r * 24, .36, .15, .5, human=.03)
		if r == 3:
			s.play(pad, a, r * 24, .07, .3, .5, up=-12)
	s.add(piano(midi("A2"), 4), 120, .25, 0, .5)
	s.add(piano(midi("E4"), 4), 120.1, .2, 0, .5)
	s.save("ngon-den-khuya", "Ngọn đèn khuya", 2.8, 7000)


def gio_qua_dong():
	s = Song(80, 36 * 4, 5)
	# thang âm ngũ cung D F G A C
	q = ["D4:1.5 F4:.5 G4:1 A4:1 C5:1.5 A4:.5 G4:2 A4:.5 G4:.5 F4:1 D4:1 F4:1 G4:3 -:1",
		"A4:1 C5:1 D5:1.5 C5:.5 A4:1 G4:.5 A4:.5 F4:2 G4:1 A4:.5 G4:.5 F4:1 D4:1 D4:3 -:1",
		"D5:1.5 F5:.5 D5:1 C5:1 A4:.5 C5:.5 D5:1 A4:2 G4:1 C5:1 A4:.5 G4:.5 F4:1 G4:.5 A4:.5 G4:3 -:0"]
	drone = ["D3 A3", "D3 A3", "C3 G3", "G2 D3"]
	run = [midi(x) for x in "D4 F4 G4 A4 C5 D5 F5 G5 A5 C6".split()]
	for b in range(36):
		for m in chord(drone[b % 4]):
			s.add(pad(m, 4 * s.b, 5), b * 4, .12, 0, .4)
		if b >= 4:
			lo, hi = chord(drone[b % 4])
			s.play(pluck, [(0, 2, lo), (1, 1, hi), (1.5, 1, hi + 12), (2.5, 1, hi), (3, 1, lo + 12)], b * 4, .14, -.35, .35)
	for r, k in ((4, 0), (8, 1), (12, 0), (16, 2), (20, 1), (24, 2), (28, 0), (32, 1)):
		s.play(pluck, q[k], r * 4, .34, .15, .5, bend=1, human=.02)
	for r in (3, 11, 19, 27):  # vuốt dây kiểu á
		for j, m in enumerate(reversed(run)):
			s.add(pluck(m, 1), r * 4 + 2.6 + j * .11, .14, .5 - j * .08, .6)
	for r in (16, 24):
		s.play(lead, q[2], r * 4, .05, -.3, .9, up=0)
	wind = lowpass(lowpass(RNG.standard_normal(s.n), 500), 500)
	s.dry += wind * .12 * (.5 + .5 * np.sin(np.arange(s.n) / SR * .55)) ** 2
	s.save("gio-qua-dong", "Gió qua đồng", 2.6)


def chuyen_xe_dem():
	bars = 48
	s = Song(100, bars * 4)
	ch = ["A3 C4 E4", "F3 A3 C4", "C4 E4 G4", "G3 B3 D4"]
	low = [midi(x) for x in ("A1", "F1", "C2", "G1")]
	m1 = "E5:1.5 D5:.5 C5:1 A4:1 C5:2.5 -:1.5 G4:1.5 C5:.5 E5:1 D5:1 D5:2 B4:1 -:1"
	m2 = "A5:1.5 G5:.5 E5:2 F5:1 E5:1 C5:2 E5:1.5 D5:.5 C5:1 G4:1 B4:1 D5:3"
	for b in range(bars):
		i, at = b % 4, b * 4
		tones = chord(ch[i])
		for j, m in enumerate(tones):
			s.add(pad(m, 4 * s.b, 9), at, .1, -.4 + j * .4, .4)
		if b >= 4 and b < 46:
			s.play(bass, [(k / 2, .42, low[i] + 12 * (k % 2)) for k in range(8)], at, .3, send=.03, human=0)
		if b >= 8 and b < 44 and b // 4 != 6:
			for k in range(4):
				s.add(kick(), at + k, .6, 0, .02)
				s.add(noise_hit(.05, 90), at + k + .5, .12, .3, .05)
			for k in (1, 3):
				s.add(noise_hit(.24, 18, .5), at + k, .24, 0, .5)
		seq = [tones[0], tones[1], tones[2], tones[1] + 12]
		s.play(pluck, [(k / 4, .2, seq[k % 4] + 12) for k in range(16)], at, .07, .45 if b % 2 else -.45, .4, human=0)
	for r, m in ((12, m1), (16, m1), (20, m2), (28, m1), (32, m2), (36, m2), (40, m1)):
		s.play(lead, m, r * 4, .16, .05, .45)
	s.save("chuyen-xe-dem", "Chuyến xe đêm", 2)


def ngu_ngoan():
	s = Song(84, 40 * 3, 5)
	ch = ["C3 G3 E4", "A2 E3 C4", "F2 C3 A3", "G2 D3 B3"] * 2
	a = "G5:2 E5:1 C5:2 E5:1 F5:1 E5:1 F5:1 D5:3 G5:2 E5:1 C6:2 A5:1 A5:1 G5:1 F5:1 G5:3"
	b = "C6:2 B5:1 A5:2 E5:1 F5:1 G5:1 A5:1 G5:2 D5:1 E5:2 G5:1 E5:2 C5:1 D5:1 E5:1 D5:1 C5:3"
	for r in range(5):
		for i, c in enumerate(ch):
			at, t = (r * 8 + i) * 3, chord(c)
			if r == 4 and i == 7:
				t = chord("C3 G3 E4")
			s.play(box, [(0, 1, t[0] + 12), (1, 1, t[1] + 12), (2, 1, t[2] + 12)], at, .13, -.3, .4)
			if r in (1, 2, 3):
				for m in t:
					s.add(pad(m, 3 * s.b, 3), at, .09, 0, .4)
		s.play(box, (a, b, a, b, a)[r] if r < 4 else a[:a.rindex("G5:3")] + "C6:3", r * 24, .3, .15, .5, human=.03)
	s.save("ngu-ngoan", "Ngủ ngoan", 2.6)


# ---- giai điệu đã thuộc phạm vi công cộng, tự phối và tự tổng hợp âm thanh ----
def bach():
	bars = """C4 E4 G4 C5 E5|C4 D4 A4 D5 F5|B3 D4 G4 D5 F5|C4 E4 G4 C5 E5|C4 E4 A4 E5 A5|C4 D4 F#4 A4 D5
B3 D4 G4 D5 G5|B3 C4 E4 G4 C5|A3 C4 E4 G4 C5|D3 A3 D4 F#4 C5|G3 B3 D4 G4 B4|G3 Bb3 E4 G4 C#5
F3 A3 D4 A4 D5|F3 Ab3 D4 F4 B4|E3 G3 C4 G4 C5|E3 F3 A3 C4 F4|D3 F3 A3 C4 F4|G2 D3 G3 B3 F4
C3 E3 G3 C4 E4|C3 G3 Bb3 C4 E4|F2 F3 A3 C4 E4|F#2 C3 A3 C4 Eb4|Ab2 F3 B3 C4 D4|G2 F3 G3 B3 D4
G2 E3 G3 C4 E4|G2 D3 G3 C4 F4|G2 D3 G3 B3 F4|G2 Eb3 A3 C4 F#4|G2 E3 G3 C4 G4|G2 D3 G3 C4 F4
G2 D3 G3 B3 F4|C2 C3 G3 Bb3 E4""".replace("\n", "|").split("|")
	s = Song(66, 35 * 4, 5)
	for b, c in enumerate(bars):
		n = chord(c)
		swell = .24 + .07 * np.sin(b / 31 * np.pi)
		for h in (0, 2):
			s.play(piano, [(0, 2, n[0]), (.25, 1.75, n[1])] +
				[(.5 + k * .25, .5, n[2 + k % 3]) for k in range(6)], b * 4 + h, swell, 0, .35)
	end = ["C2 C3 F3 A3 C4 F4 C4 A3 C4 A3 F3 A3 F3 D3 F3 D3", "C2 B2 G4 B4 D5 F5 D5 B4 D5 B4 G4 B4 D4 F4 E4 D4"]
	for b, c in enumerate(end):
		s.play(piano, [(k / 4, 2 if k < 2 else .5, m) for k, m in enumerate(chord(c))], (32 + b) * 4, .24, 0, .35)
	for m in chord("C2 C3 E4 G4 C5"):
		s.add(piano(m, 4 * s.b), 136, .22, 0, .4)
	s.save("bach-prelude-do-truong", "Prelude Đô trưởng, BWV 846", 2.4, artist="J. S. Bach")


def hoan_ca():
	s = Song(104, 3 * 64 + 8, 4)
	p = "E4:1 E4:1 F4:1 G4:1 G4:1 F4:1 E4:1 D4:1 C4:1 C4:1 D4:1 E4:1 "
	a1, a2 = p + "E4:1.5 D4:.5 D4:2 ", p + "D4:1.5 C4:.5 C4:2 "
	b = "D4:1 D4:1 E4:1 C4:1 D4:1 E4:.5 F4:.5 E4:1 C4:1 D4:1 E4:.5 F4:.5 E4:1 D4:1 C4:1 D4:1 G3:2 "
	tune = a1 + a2 + b + a2
	cs = "C G C G C G C C G G G G C G C G".split()
	A1, A2 = "C G C G".split(), "C G C C".split()
	cs = A1 + A2 + ["G", "G", "C", "G"] + A2
	v = dict(C="C3 G3 C4 E4", G="G2 D3 G3 B3")
	for r in range(3):
		for i, c in enumerate(cs):
			n, at = chord(v[c]), r * 64 + i * 4
			s.play(pluck, [(k / 2, .8, n[[0, 2, 3, 2, 1, 2, 3, 2][k]]) for k in range(8)], at, .16, -.3, .3)
			if r:
				for m in n[1:]:
					s.add(pad(m, 4 * s.b, 5), at, .07 * r, 0, .4)
		s.play(pluck, tune, r * 64, .4, .15, .4, up=12 if r == 1 else 0)
		if r == 2:
			s.play(pluck, tune, r * 64, .2, .4, .4, up=12)
			s.play(lead, tune, r * 64, .06, -.2, .6, up=12)
	for k, m in enumerate(chord("C3 G3 C4 E4 G4 C5")):
		s.add(pluck(m, 4), 192 + k * .12, .3, 0, .5)
	s.save("beethoven-hoan-ca", "Khải hoàn ca", 2, artist="L. van Beethoven")


def dem_thanh():
	s = Song(88, 3 * 72 + 6, 5)
	tune = ("G4:1.5 A4:.5 G4:1 E4:3 G4:1.5 A4:.5 G4:1 E4:3 D5:2 D5:1 B4:3 C5:2 C5:1 G4:3 "
		"A4:2 A4:1 C5:1.5 B4:.5 A4:1 G4:1.5 A4:.5 G4:1 E4:3 A4:2 A4:1 C5:1.5 B4:.5 A4:1 G4:1.5 A4:.5 G4:1 E4:3 "
		"D5:2 D5:1 F5:1.5 D5:.5 B4:1 C5:3 E5:3 C5:1.5 G4:.5 E4:1 G4:1.5 F4:.5 D4:1 C4:6")
	cs = "C C C C G G C C F F C C F F C C G G C C C G C C".split()
	v = dict(C="C3 G3 C4 E4", G="G2 D3 G3 B3", F="F2 C3 F3 A3")
	for r in range(3):
		for i, c in enumerate(cs):
			n, at = chord(v[c]), r * 72 + i * 3
			s.play(box, [(0, 1, n[0] + 12), (1, 1, n[2] + 12), (2, 1, n[3] + 12)], at, .12, -.3, .4)
			for m in n:
				s.add(pad(m, 3 * s.b, 4), at, .05 + .025 * r, 0, .4)
		s.play((piano, box, box)[r], tune, r * 72, .34, .1, .5, up=12)
		if r == 2:
			s.play(piano, tune, r * 72, .22, .2, .5)
	for k, m in enumerate(chord("C4 G4 C5 E5 G5 C6")):
		s.add(box(m, 2), 216 + k * .2, .2, 0, .6)
	s.save("dem-thanh-vo-cung", "Đêm thánh vô cùng", 3, artist="F. X. Gruber")


ALL = dict(mua=hien_nha_chieu_mua, den=ngon_den_khuya, gio=gio_qua_dong, xe=chuyen_xe_dem,
	ngu=ngu_ngoan, bach=bach, hoanca=hoan_ca, demthanh=dem_thanh)

if __name__ == "__main__":
	OUT.mkdir(exist_ok=True)
	for k in sys.argv[1:] or ALL:
		ALL[k]()
