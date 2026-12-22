#!/usr/bin/env python3
"""Tạo 100 bài bổ sung: bìa, danh mục src/songs-more.json và file mp3.

Chạy: python3 tools/tao_them.py [id ...]      chỉ làm bìa và danh mục: python3 tools/tao_them.py --bia
Bài sáng tác được soạn theo quy tắc hoà âm với hạt giống cố định, nên chạy lại vẫn ra đúng bài đó.
"""
import json, random, sys
from functools import lru_cache
from multiprocessing import Pool
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).parent))
import tao_nhac as t
from bia import cover
from giai_dieu import TUNES

t.SR = 32000
ROOT = Path(__file__).resolve().parent.parent
for _n in ("piano", "rhodes", "pluck", "box", "pad", "bass", "lead"):
	setattr(t, _n, lru_cache(600)(getattr(t, _n)))

# (id, tên, giọng: số nửa cung so với Đô/La, nhịp/phút)
OWN = {
	"lofi": ("Lo-fi", "mua hoc", [("tra-nguoi", "Tách trà nguội", 0, 72), ("meo-ngu-ngay", "Mèo ngủ ngày", 5, 78), ("ban-hoc-goc-phong", "Bàn học góc phòng", -2, 82), ("ve-tau-cu", "Vé tàu cũ", 3, 74), ("seoul-chieu-thu", "Seoul chiều thu", -4, 80), ("may-anh-phim", "Máy ảnh phim", 2, 86), ("o-trong-suot", "Chiếc ô trong suốt", -3, 70), ("tiem-sach-cu", "Tiệm sách cũ", 4, 76), ("tin-nhan-chua-gui", "Tin nhắn chưa gửi", -5, 73), ("den-ban-vang", "Đèn bàn vàng", 1, 79), ("ao-len-mong", "Áo len mỏng", 6, 84), ("khung-cua-so-xanh", "Khung cửa sổ xanh", -1, 75)]),
	"piano": ("Piano độc tấu", "mua hoc", [("thu-tay", "Thư tay", 0, 66), ("mua-tren-mai-ngoi", "Mưa trên mái ngói", -2, 72), ("vienna-thang-muoi", "Vienna tháng Mười", 3, 88), ("can-phong-trong", "Căn phòng trống", -4, 60), ("buoc-chan-tren-tuyet", "Bước chân trên tuyết", 5, 70), ("hoa-kho", "Hoa khô", 2, 64), ("loi-chua-noi", "Lời chưa nói", -3, 68), ("ao-khoac-xam", "Chiếc áo khoác xám", 1, 74), ("tam-anh-gia-dinh", "Tấm ảnh gia đình", 4, 62), ("nhung-ngay-cham", "Những ngày chậm", -1, 58)]),
	"synth": ("Synth, trống máy", "pho", [("neon-hongdae", "Neon Hongdae", 0, 108), ("dai-lo-khong-ngu", "Đại lộ không ngủ", 3, 112), ("berlin-2-gio-sang", "Berlin 2 giờ sáng", -2, 118), ("thang-may-kinh", "Thang máy kính", 5, 100), ("mat-kinh-hong", "Mắt kính hồng", 2, 110), ("cao-toc-ven-bien", "Cao tốc ven biển", -4, 104), ("tin-hieu-xa", "Tín hiệu xa", 1, 96), ("san-thuong-thang-tam", "Sân thượng tháng Tám", 4, 106), ("bang-cassette", "Băng cassette", -3, 102), ("den-do-120-giay", "Đèn đỏ 120 giây", -1, 114)]),
	"guitar": ("Guitar thùng", "sang", [("nang-qua-re-cua", "Nắng qua rèm cửa", 0, 96), ("xe-dap-ven-song", "Xe đạp ven sông", 2, 108), ("banh-mi-nong", "Bánh mì nóng", -3, 100), ("doi-hoa-cai", "Đồi hoa cải", 4, 92), ("lisbon-doc-nang", "Lisbon dốc nắng", -5, 104), ("vuon-sau-nha", "Vườn sau nhà", 1, 88), ("chuyen-pha-som", "Chuyến phà sớm", -2, 94), ("ban-cong-tang-ba", "Ban công tầng ba", 5, 98), ("mu-roi", "Chiếc mũ rơm", 3, 110), ("duong-lang", "Đường làng", -4, 90)]),
	"dongque": ("Dây gảy, ngũ cung", "dongque sang", [("sen-som", "Sen sớm", 0, 76), ("ben-nuoc", "Bến nước", 2, 70), ("dem-ram", "Đêm rằm", -3, 66), ("khoi-bep-chieu", "Khói bếp chiều", 4, 74), ("ruong-bac-thang", "Ruộng bậc thang", -2, 82), ("den-long-hoi-an", "Đèn lồng Hội An", 5, 78), ("con-do-ngang", "Con đò ngang", -5, 68), ("hanok-dau-xuan", "Hanok đầu xuân", 1, 80)]),
	"ngu": ("Hộp nhạc, nền mây", "ngu", [("chan-bong", "Chăn bông", 0, 76), ("dom-dom", "Đom đóm", 3, 84), ("may-ngang-dau-giuong", "Mây ngang đầu giường", -2, 62), ("ngan-ha-nho", "Ngân hà nhỏ", 5, 60), ("cuu-dem-nguoc", "Cừu đếm ngược", 2, 88), ("bien-lang", "Biển lặng", -4, 58), ("sao-dan-tran-nha", "Sao dán trần nhà", 4, 80), ("hoi-tho-cham", "Hơi thở chậm", -3, 56), ("gau-bong-cu", "Gấu bông cũ", 1, 86)]),
	"cafe": ("Bossa, quán nhỏ", "cafe", [("espresso-doi", "Espresso đôi", 0, 124), ("goc-pho-paris", "Góc phố Paris", 3, 116), ("ghe-may", "Ghế mây", -2, 120), ("chu-nhat-khong-ke-hoach", "Chủ nhật không kế hoạch", 5, 112), ("vay-hoa-nhi", "Váy hoa nhí", 2, 128), ("ly-soda-chanh", "Ly soda chanh", -4, 132), ("quan-quen", "Quán quen", 1, 118), ("milano-som-mai", "Milano sớm mai", -3, 122)]),
}
PROGS = {
	"lofi": ["Fmaj7 Em7 Dm7 G7", "Dm7 G7 Cmaj7 Am7", "Am7 Dm7 Fmaj7 E7", "Cmaj7 Am7 Fmaj7 G7", "Fmaj7 G7 Em7 Am7"],
	"piano": ["Am F C G", "C G Am Em F C F G", "Am Em F C Dm Am E Am", "F G Em Am", "C Am F G"],
	"synth": ["Am F C G", "F G Am Em", "Am G F G", "Dm F Am G", "F C G Am"],
	"guitar": ["C G Am F", "C F C G", "Am F C G", "F G C Am", "C Em F G"],
	"dongque": ["C C Am G", "Am C G Am", "C G Am C", "Am Am G C"],
	"ngu": ["C Am F G", "C F C G", "F C Dm G", "C Em F G"],
	"cafe": ["Dm7 G7 Cmaj7 A7", "Cmaj7 Am7 Dm7 G7", "Fmaj7 Em7 Dm7 Cmaj7", "Am7 Dm7 G7 Cmaj7", "Fmaj7 G7 Em7 A7"],
}
QUAL = {"": (0, 4, 7), "m": (0, 3, 7), "7": (0, 4, 7, 10), "maj7": (0, 4, 7, 11), "m7": (0, 3, 7, 10)}
MAJOR, PENTA = (0, 2, 4, 5, 7, 9, 11), (0, 2, 4, 7, 9)
RHY = {4: [(1.5, .5, 1, 1), (1, .5, .5, 2), (.5, .5, 1, 1.5, .5), (1, 1, 1.5, .5), (-1, .5, .5, 1, 1), (-.5, .5, .5, .5, 2), (2, 1, 1), (1.5, 1.5, 1)],
	3: [(2, 1), (1, 1, 1), (1.5, .5, 1), (1, .5, .5, 1), (-1, 1, 1)]}


def parse(name):
	i = 2 if name[1:2] in ("#", "b") else 1
	return t.midi(name[:i] + "4") % 12, QUAL[name[i:]]


def tones(name, low):
	root, q = parse(name)
	first = low + (root - low) % 12
	return [first + x for x in q]


def compose(rng, style, prog, bar):
	"""Giai điệu 16 ô nhịp dạng A A' B A'': nốt ở phách mạnh thuộc hợp âm, nốt lướt đi liền bậc."""
	scale = PENTA if style in ("dongque", "ngu") else MAJOR
	steps = [m for m in range(60, 86) if m % 12 in scale]

	def phrase(shape, lo, hi, at, end=None):
		out, cur = [], rng.choice([m for m in tones(prog[at % len(prog)], 64)])
		for b in range(4):
			inside = {m % 12 for m in tones(prog[(at + b) % len(prog)], 60)}
			fit = [m for m in range(lo, hi + 1) if m % 12 in inside and m % 12 in scale] or steps
			pat = shape[b % 3] if b < 3 else shape[3]
			x = b * bar
			for d in pat:
				if d < 0:
					x -= d
					continue
				if (x - b * bar) % 2 == 0 or d >= 1.5:
					near = sorted(fit, key=lambda m: abs(m - cur - rng.choice((-3, 0, 2, 4))))
					cur = near[0] if near[0] != cur or len(near) < 2 or rng.random() < .3 else near[1]
				else:
					i = min(range(len(steps)), key=lambda k: abs(steps[k] - cur)) + rng.choice((-1, 1))
					cur = steps[max(0, min(len(steps) - 1, i))]
				out.append((x, d * .95, cur))
				x += d
		if end is not None:  # kết câu về nốt ổn định gần nhất
			inside = tones(prog[(at + 3) % len(prog)], 60)
			pc = inside[0] % 12 if end else inside[2] % 12
			x, d, m = out[-1]
			out[-1] = (x, d, min((k for k in range(55, 86) if k % 12 == pc), key=lambda k: abs(k - m)))
		return out

	long = [(bar,), (bar - 1, -1), (1, bar - 1)]
	sa = [rng.choice(RHY[bar]) for _ in range(2)]
	sb = [rng.choice(RHY[bar]) for _ in range(2)]
	A = phrase([sa[0], sa[1], sa[0], rng.choice(long)], 62, 77, 0, 0)
	B = phrase([sb[0], sb[1], sb[0], rng.choice(long)], 67, 83, 8, 0)
	last = [n for n in A if n[0] < 3 * bar]
	root = parse(prog[3 % len(prog)])[0]
	near = lambda m: min((k for k in range(55, 86) if k % 12 == root), key=lambda k: abs(k - m))
	A2 = last + [(3 * bar, bar * .95, near(last[-1][2]))]
	return [(x + i * 4 * bar, d, m) for i, p in enumerate((A, A2, B, A2)) for x, d, m in p]


def arrange(rng, style, bpm, cb, bar, prog, tune, pickup, key, seconds=84):
	"""Phối một giai điệu theo phong cách. prog: hợp âm, mỗi hợp âm cb phách; bar: số phách một ô nhịp."""
	loop = len(prog) * cb
	turns = max(2, round(seconds * bpm / 60 / loop))
	intro = min(loop, 4 * bar) if loop * 60 / bpm > 12 else loop
	intro = -(-max(intro, pickup) // cb) * cb
	total = intro + turns * loop
	s = t.Song(bpm, total + bar, 4)
	t.RNG = np.random.default_rng(rng.randrange(1 << 30))
	k = key if key > -6 else key + 12
	lofi, cafe = style == "lofi", style == "cafe"
	box = style == "box" or (style == "ngu" and bpm >= 70)
	amb = style == "ambient" or (style == "ngu" and not box)
	lead = {"lofi": (rng.choice((t.rhodes, t.piano, t.box)), .27), "piano": (t.piano, .36), "synth": (t.lead, .16), "guitar": (t.pluck, .36),
		"dongque": (t.pluck, .36), "cafe": (rng.choice((t.rhodes, t.piano)), .3)}.get(style, (t.box, .3) if box else (t.piano, .3))
	pat = rng.randrange(3)

	def chord(name, at, d, level):
		if name == "-":
			return
		n = [m + k for m in tones(name, 50)]
		low = tones(name, 38)[0] + k
		low -= 12 if low > 46 else 0
		at8 = [i / 2 for i in range(int(d * 2))]
		if lofi:
			for i, m in enumerate(n):
				s.add(t.rhodes(m, round(d * .6 * s.b, 3)), at + i * .03, .16, -.25 + i * .15, .3)
				if d >= 4:
					s.add(t.rhodes(m, round(.8 * s.b, 3)), at + (2.55, 1.5, 3.05)[pat], .1, -.25 + i * .15, .3)
			if level:
				s.play(t.bass, [(0, 1.5, low)] + ([(2.5, 1.2, low + (0, 7, 0)[pat])] if d >= 4 else []), at, .32, send=.02)
		elif cafe:
			for h in ((0, 1.5, 3) if d >= 4 else (0, 1.5) if d >= 3 else (0,)):
				for i, m in enumerate(n):
					s.add(t.pluck(m, .3), at + h + i * .02, .13, -.35 + i * .1, .25)
			s.play(t.bass, [(0, 1.4, low), (1.5, .45, low + 7), (2, 1.4, low + 7), (3.5, .45, low)][:4 if d >= 4 else 2], at, .32, send=.02)
		elif style == "synth":
			for i, m in enumerate(n):
				s.add(t.pad(m, round(d * s.b, 3), 8), at, .09, -.4 + i * .4, .4)
			if level:
				s.play(t.bass, [(x, .42, low + 12 * (int(x * 2) % 2 if pat else 0)) for x in at8], at, .28, send=.03, human=0)
			arp = [n[0], n[1], n[2], n[1] + 12] if pat < 2 else [n[2] + 12, n[1] + 12, n[0] + 12, n[2]]
			s.play(t.pluck, [(i / 4, .2, arp[i % 4] + 12) for i in range(int(d * 4))], at, .065, .4, .4, human=0)
		elif amb:
			for i, m in enumerate(n + [low + 12]):
				s.add(t.pad(m, round(d * s.b, 3), 4), at, .11, -.5 + i * .3, .6)
			s.play(t.box, [(rng.choice(at8), 1, rng.choice(n) + 24)], at, .05, rng.uniform(-.7, .7), .9)
		elif style == "dongque":
			for m in (low + 12, low + 19):
				s.add(t.pad(m, round(d * s.b, 3), 5), at, .11, 0, .4)
			s.play(t.pluck, [(0, 2, low + 12), (1, 1, low + 19), (1.5, 1, low + 24)] + ([(2.5, 1, low + 19), (3, 1, low + 24)] if d >= 4 else []), at, .14, -.35, .35)
		else:  # piano, guitar, box: rải hợp âm
			inst, v = (t.piano, .17) if style == "piano" else (t.box, .13) if box else (t.pluck, .17)
			up = 12 if box else 0
			seq = [low + up, n[0] + up, n[1] + up, n[2] + up]
			order = ((0, 2, 3, 2, 1, 2, 3, 2), (0, 1, 2, 3, 2, 1, 2, 1), (0, 3, 2, 3, 1, 3, 2, 3))[pat]
			fast = bpm > 125 and cb in (3, 6)
			for i, x in enumerate(range(int(d)) if fast or box else at8):
				s.add(inst(seq[order[(i * (2 if fast or box else 1)) % 8]], round(1.6 * s.b, 3)), at + x + rng.uniform(0, .012), v, -.3 + .08 * (i % 4), .35)
			if level > 1:
				for m in n:
					s.add(t.pad(m, round(d * s.b, 3), 4), at, .06, 0, .4)

	for i in range(int(intro / cb)):
		chord(prog[i % len(prog)], i * cb, cb, 0)
	for r in range(turns):
		at, high = intro + r * loop, r % 3 == 1
		for i, c in enumerate(prog):
			chord(c, at + i * cb, cb, 1 + (r > 0))
		inst, v = lead
		if r == 1 and style in ("piano", "guitar") and turns > 2:
			v *= .85
		up = k + (12 if high and max(m for *_, m in tune) + k < 78 else 0)
		s.play(inst, tune, at - pickup, v, .15, .5 if style != "cafe" else .3, up=up, human=.02, **({"bend": 1} if style == "dongque" else {}))
		if r == turns - 1 and style in ("guitar", "box", "synth"):
			s.play(t.box if style != "box" else t.piano, tune, at - pickup, v * .35, -.3, .6, up=k + (0 if style == "box" else 12))
	for i, m in enumerate(tones(prog[-1] if prog[-1] != "-" else prog[0], 50)):  # hợp âm kết
		inst = {"lofi": t.rhodes, "cafe": t.rhodes, "piano": t.piano}.get(style, t.box if box else t.piano if amb else t.pluck)
		s.add(inst(m + k, 2.5), total + i * .09, .2, -.2 + i * .15, .5)

	drums = {"lofi": .5, "synth": .58}.get(style)
	bars = int(total / bar)
	for b in range(int(intro / bar), bars):
		if drums and (b - int(intro / bar)) % 16 != 15:
			hits = (0, 2.5) if lofi and bar == 4 else (0,) if lofi or bar == 3 else (0, 1, 2, 3)
			for x in hits:
				s.add(t.kick(), b * bar + x, drums, 0, .02)
			for x in (1, 3) if bar == 4 else (2,):
				s.add(t.noise_hit(.2, 24, .4), b * bar + x + (.02 if lofi else 0), .2, .05, .3)
			for i in range(bar * 2):
				s.add(t.noise_hit(.05, 85), b * bar + i / 2 + (.09 if lofi and i % 2 else 0), .06 + .04 * (i % 2), .3, .05)
		if cafe:
			for i in range(bar * 2):
				s.add(t.noise_hit(.06, 60), b * bar + i / 2, .05 + .04 * (i % 2), .4, .1)
			for x in (0, 1.5, 3) if b % 2 == 0 else (1, 2):
				if x < bar:
					s.add(t.noise_hit(.03, 140, 1), b * bar + x, .13, -.4, .3)
	if lofi:
		s.dry += t.lowpass(t.RNG.standard_normal(s.n), 1800) * .012
		for _ in range(int(s.n / t.SR * 5)):
			s.add(t.noise_hit(.02, 300), rng.uniform(0, total), rng.uniform(.01, .05), rng.uniform(-.9, .9), .3)
	if amb or style == "dongque":
		air = t.lowpass(t.lowpass(t.RNG.standard_normal(s.n), 500), 500)
		s.dry += air * .08 * (.5 + .5 * np.sin(np.arange(s.n) / t.SR * .5)) ** 2
	return s


def catalog():
	rows = []
	for style, (label, groups, songs) in OWN.items():
		for id_, title, key, bpm in songs:
			rows.append(dict(id=id_, title=title, artist=label, groups=groups, own=True, style=style, key=key, bpm=bpm))
	for id_, title, who, groups, style, bpm, cb, pickup, prog, notes in TUNES:
		rows.append(dict(id=id_, title=title, artist=who, groups=groups, own=False, style=style, bpm=bpm, cb=cb, pickup=pickup, prog=prog.split(), notes=notes))
	return rows


def render(row):
	rng = random.Random("goc-nhac/" + row["id"])
	if row["own"]:
		prog = rng.choice(PROGS[row["style"]]).split()
		bar = 3 if row["style"] in ("ngu", "piano") and rng.random() < .45 else 4
		tune = compose(rng, row["style"], prog, bar)
		s = arrange(rng, row["style"], row["bpm"], bar, bar, (prog * 16)[:16], tune, 0, row["key"])
	else:
		tune, n = t.line(" ".join(x if ":" in x else x + ":1" for x in row["notes"].split()))
		cb, prog = row["cb"], row["prog"]
		if abs(n - len(prog) * cb) > .01:
			raise ValueError(f"{row['id']}: {n} phách, hợp âm {len(prog) * cb}")
		s = arrange(rng, row["style"], row["bpm"], cb, 3 if cb in (3, 6) else 4, prog, tune, row["pickup"], 0)
	tone = {"lofi": 5200, "ngu": 7000, "ambient": 6500}.get(row["style"], 9000)
	s.save(row["id"], row["title"], 3 if tone in (7000, 6500) else 1.8, tone, "Góc nhạc của tôi" if row["own"] else row["artist"].split(",")[0], rate="72k")
	return row["id"], int((s.n) / t.SR)


if __name__ == "__main__":
	rows, args = catalog(), sys.argv[1:]
	assert len({r["id"] for r in rows}) == len(rows)
	path = ROOT / "src" / "songs-more.json"
	old = {r["id"]: r["duration"] for r in json.loads(path.read_text())} if path.exists() else {}
	if args != ["--bia"]:
		with Pool() as pool:
			for id_, sec in pool.imap_unordered(render, [r for r in rows if not args or r["id"] in args]):
				old[id_] = sec
	out = []
	for i, r in enumerate(rows):
		svg, color = cover(i, r["id"], r["style"], r["groups"])
		(ROOT / "public" / "bia" / f"{r['id']}.svg").write_text(svg)
		out.append(dict(id=r["id"], title=r["title"], artist=r["artist"], color=color, own=r["own"], groups=r["groups"].split(), duration=old.get(r["id"], 0)))
	path.write_text("[\n" + ",\n".join(json.dumps(o, ensure_ascii=False) for o in out) + "\n]\n")
	print(len(out), "bài")
