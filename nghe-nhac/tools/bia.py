"""Vẽ bìa SVG: 16 cảnh, 12 bảng màu, ghép theo phong cách bài."""
import math, random

# trời trên, trời dưới, khối đậm, khối vừa, sáng, nhấn, màu chủ đạo của giao diện
PALS = [
	("#f7c9c0", "#f3e3d3", "#7d3b4c", "#c9727a", "#fff6ec", "#e2574c", "#c25a68"),
	("#8fb8de", "#e3eef5", "#26456e", "#5b86b8", "#ffffff", "#f2a65a", "#3f74ad"),
	("#cdb7ee", "#f6d5e5", "#4b3a7c", "#8b74c4", "#fffaf0", "#f08fb0", "#7f68c2"),
	("#ffd49a", "#f79a7a", "#7a2f3f", "#cf5f55", "#fff3d6", "#2f6f7e", "#d9683f"),
	("#1d2a57", "#6a5fae", "#0f1733", "#3b3f86", "#ffeec2", "#ff8fb4", "#5a5bb5"),
	("#a7d3c8", "#f1ecd2", "#2c5a55", "#5f9b8d", "#fffdf2", "#e9825a", "#3f8a7c"),
	("#3a1740", "#d3567f", "#1f0b26", "#7c2d63", "#ffe3d0", "#ffb35c", "#b53f78"),
	("#e9dccb", "#cfa98a", "#4a2f25", "#93644a", "#fffaf1", "#c8473c", "#9a6242"),
	("#bfe0ef", "#fbd9e1", "#4a5f8f", "#8fa9d6", "#ffffff", "#ef6f8e", "#6487c9"),
	("#0f3d4c", "#3f9a9c", "#082029", "#1f6a74", "#fdf0cf", "#ff9e6d", "#2b8791"),
	("#f3d36b", "#f4b04c", "#6a3b1e", "#c67b2c", "#fff9e3", "#d9473f", "#c98326"),
	("#c4d99a", "#f3f0cc", "#3b5b2c", "#7fa450", "#fffef0", "#e56a55", "#6b9440"),
]


def sun(r, p, x, y, s): return f'<circle cx="{x}" cy="{y}" r="{s}" fill="{p[4]}"/>'


def hills(r, p, y):
	a, b, c = (r.randint(-30, 30) for _ in range(3))
	return (f'<path d="M0 {y}q90 {-70 + a} 190 {-20}t210 {b}v300H0z" fill="{p[3]}" opacity=".55"/><path d="M0 {y + 42}q110 {-60 + c} 220 -8t180 -12v260H0z" fill="{p[3]}"/>'
		f'<path d="M0 {y + 92}q130 {-44 + a} 240 0t160 -16v200H0z" fill="{p[2]}"/>')


def sea(r, p):
	x, y = r.randint(110, 290), r.randint(120, 170)
	glint = "".join(f'<path d="M{x - w} {232 + i * 24}h{2 * w}" opacity="{.9 - i * .13:.2f}"/>' for i, w in enumerate((62, 44, 54, 30, 38, 18)))
	b = r.choice((70, 300))
	return sun(r, p, x, y, 62) + f'<path d="M0 210h400v190H0z" fill="{p[3]}"/><path d="M0 300q100-22 200 0t200 0v100H0z" fill="{p[2]}" opacity=".55"/><g stroke="{p[4]}" stroke-width="6" stroke-linecap="round">{glint}</g><path d="M{b - 34} 262h72l-14 22h-46z" fill="{p[2]}"/><path d="M{b} 256v-74l40 66z" fill="{p[4]}"/><path d="M{b - 6} 256v-58l-26 50z" fill="{p[5]}"/>'


def mountain(r, p):
	x = r.randint(150, 250)
	return sun(r, p, 400 - x - 60 + r.randint(0, 60), 104, 40) + f'<path d="M{x - 190} 300 {x} 92 {x + 200} 300z" fill="{p[3]}"/><path d="M{x} 92 {x + 200} 300H{x + 30}l-22-90z" fill="{p[2]}" opacity=".5"/><path d="M{x} 92l44 46-20 6-16-12-18 18-14-14-20 6z" fill="{p[4]}"/>' + hills(r, p, 286)


def city(r, p):
	out, x = "", -6
	while x < 400:
		w, h = r.randint(44, 74), r.randint(110, 250)
		wins = "".join(f'<path d="M{x + 10 + i * 17} {400 - h + 16 + j * 26}h9v13h-9z"/>' for i in range((w - 14) // 17) for j in range(h // 26 - 1) if r.random() < .55)
		out += f'<path d="M{x} {400 - h}h{w}v{h}h-{w}z" fill="{p[2] if r.random() < .6 else p[3]}"/><g fill="{r.choice((p[4], p[5]))}">{wins}</g>'
		x += w + r.randint(0, 6)
	return sun(r, p, r.randint(90, 310), 90, 40) + out


def cup(r, p):
	return (f'<circle cx="200" cy="170" r="128" fill="{p[4]}" opacity=".45"/><path d="M0 312h400v88H0z" fill="{p[2]}"/><ellipse cx="196" cy="318" rx="116" ry="15" fill="{p[4]}"/>'
		f'<path d="M112 200h160v56q0 56-54 56h-52q-54 0-54-56z" fill="{p[5]}"/><path d="M226 200h46v56q0 56-54 56h-20q34-40 28-112z" fill="{p[2]}" opacity=".28"/><path d="M272 218q48-4 44 30t-52 34" fill="none" stroke="{p[5]}" stroke-width="15"/><ellipse cx="192" cy="200" rx="80" ry="13" fill="{p[2]}"/>'
		f'<path d="M160 172q-20-22 0-44t0-42M196 172q-20-22 0-44t0-42M232 172q-20-22 0-44t0-42" fill="none" stroke="{p[4]}" stroke-width="8" stroke-linecap="round"/>')


def flower(r, p):
	def bloom(x, y, s, n):
		return f'<path d="M{x} {y}Q{x - 10} {y + 70} 200 300" stroke="{p[2]}" stroke-width="6" fill="none"/><g fill="{r.choice((p[5], p[4], p[3]))}">' + "".join(f'<ellipse cx="{x}" cy="{y - s}" rx="{s * .52:.0f}" ry="{s}" transform="rotate({i * 360 / n:.0f} {x} {y})"/>' for i in range(n)) + f'</g><circle cx="{x}" cy="{y}" r="{s * .42:.0f}" fill="{p[2]}"/>'
	return bloom(110, r.randint(130, 160), 34, 7) + bloom(296, r.randint(120, 170), 32, 6) + bloom(202, r.randint(80, 100), 40, 8) + f'<path d="M0 352h400v48H0z" fill="{p[2]}"/><path d="M158 250h84q-10 30 16 62t-16 60h-84q-42-28-16-60t16-62z" fill="{p[3]}"/><path d="M214 250h28q-10 30 16 62t-16 60h-34q42-50 6-122z" fill="{p[2]}" opacity=".35"/>'


def umbrella(r, p):
	rain = "".join(f'<path d="M{r.randint(10, 400)} {r.randint(0, 330)}l-8 {r.randint(20, 40)}"/>' for _ in range(34))
	return f'<g stroke="{p[4]}" stroke-width="3.500" stroke-linecap="round" opacity=".7">{rain}</g>'.replace(".500", ".5") + f'<path d="M0 338h400v62H0z" fill="{p[2]}"/><ellipse cx="206" cy="352" rx="110" ry="10" fill="{p[4]}" opacity=".3"/><g transform="rotate(-10 200 200)"><path d="M200 170v150q0 24 22 24t20-22" fill="none" stroke="{p[2]}" stroke-width="9" stroke-linecap="round"/><path d="M60 190a140 126 0 0 1 280 0q-24-18-47 0-23-18-46 0-23-18-47 0-23-18-46 0-23-18-47 0-23-18-47 0z" fill="{p[5]}"/><path d="M200 64a140 126 0 0 1 140 126q-24-18-47 0-10-90-93-126z" fill="{p[2]}" opacity=".3"/><path d="M200 64v-16" stroke="{p[2]}" stroke-width="8" stroke-linecap="round"/></g>'


def night(r, p):
	stars = "".join(f'<circle cx="{r.randint(0, 400)}" cy="{r.randint(0, 260)}" r="{r.choice((2, 2, 3, 4))}"/>' for _ in range(34))
	x = r.randint(160, 250)
	return f'<g fill="{p[4]}">{stars}</g><path d="M{x} 70a84 84 0 1 0 78 118 70 70 0 1 1-78-118z" fill="{p[4]}"/>' + "".join(f'<path d="M{a} {y}q8-34 44-30 14-34 54-24 36-20 58 14 40-4 44 40z" fill="{c}" opacity="{o}"/>' for a, y, c, o in ((-30, 330, p[3], .8), (210, 316, p[3], .9), (60, 372, p[4], .85), (270, 392, p[4], .7))) + f'<path d="M0 366h400v34H0z" fill="{p[4]}" opacity=".85"/>'


def lotus(r, p):
	petals = lambda x, y, s: f'<g transform="translate({x} {y}) scale({s})"><path d="M0 0Q-70-10-84-56-40-54 0 0zM0 0Q70-10 84-56 40-54 0 0z" fill="{p[3]}"/><path d="M0 0Q-52-34-46-92-8-62 0 0zM0 0Q52-34 46-92 8-62 0 0z" fill="{p[5]}"/><path d="M0 0Q-30-60 0-112 30-60 0 0z" fill="{p[4]}"/></g>'
	return sun(r, p, r.randint(90, 310), 110, 54) + f'<path d="M0 230h400v170H0z" fill="{p[3]}" opacity=".6"/><g fill="{p[2]}"><ellipse cx="90" cy="300" rx="92" ry="20"/><ellipse cx="310" cy="270" rx="70" ry="15" opacity=".8"/><ellipse cx="260" cy="356" rx="120" ry="24"/></g>' + petals(120, 296, 1) + petals(276, 350, r.choice((1.2, .8))) + f'<path d="M20 330h70M150 386h60M340 312h40" stroke="{p[4]}" stroke-width="5" stroke-linecap="round" opacity=".7"/>'


def lantern(r, p):
	def one(x, y, s, c): return f'<path d="M{x} 0V{y}" stroke="{p[2]}" stroke-width="3"/><g transform="translate({x} {y}) scale({s})"><path d="M-20 0h40v10h-40zM-20 92h40v10h-40z" fill="{p[2]}"/><path d="M-22 10h44q32 40 0 82h-44q-32-42 0-82z" fill="{c}"/><path d="M-8 10q-16 40 0 82M8 10q16 40 0 82" stroke="{p[4]}" stroke-width="3" fill="none" opacity=".7"/><path d="M0 102v34" stroke="{p[5]}" stroke-width="7"/></g>'
	return f'<circle cx="200" cy="190" r="150" fill="{p[4]}" opacity=".35"/>' + one(86, r.randint(50, 90), 1.1, p[3]) + one(206, r.randint(100, 140), 1.5, p[5]) + one(322, r.randint(40, 80), 1.2, p[4]) + f'<path d="M0 344q60-34 120-10h160q60-24 120 10v56H0z" fill="{p[2]}"/>'


def cassette(r, p):
	c = r.randint(-14, 14)
	return f'<circle cx="{r.randint(80, 320)}" cy="110" r="96" fill="{p[4]}" opacity=".6"/><g transform="rotate({c} 200 210)"><rect x="60" y="126" width="290" height="186" rx="16" fill="{p[2]}" opacity=".35"/><rect x="50" y="112" width="290" height="186" rx="16" fill="{p[5]}"/><path d="M72 134h246v92H72z" fill="{p[4]}"/><path d="M72 134h246v24H72z" fill="{p[3]}"/><rect x="112" y="170" width="166" height="46" rx="23" fill="{p[2]}"/><g fill="{p[4]}"><circle cx="138" cy="193" r="14"/><circle cx="252" cy="193" r="14"/></g><path d="M176 180h38v26h-38z" fill="{p[3]}"/><path d="M106 298l14-46h150l14 46z" fill="{p[2]}"/></g>'


def arcs(r, p):
	out, cs = "", [p[2], p[3], p[5], p[4]]
	for i in range(4):
		for j in range(4):
			a, b = r.sample(cs, 2)
			x, y, k = i * 100, j * 100, r.randrange(4)
			d = r.choice(("M0 0h100A100 100 0 0 1 0 100z", "M0 50a50 50 0 0 1 100 0z M0 100a50 50 0 0 1 100 0z", "M50 0a50 50 0 1 1 0 100 50 50 0 0 1 0-100z", "M0 0h100L0 100z"))
			out += f'<path d="M{x} {y}h100v100H{x}z" fill="{a}"/><path transform="translate({x} {y}) rotate({k * 90} 50 50)" d="{d}" fill="{b}"/>'
	return out


def tree(r, p):
	leaves = "".join(f'<circle cx="{200 + r.gauss(0, 58):.0f}" cy="{150 + r.gauss(0, 38):.0f}" r="{r.randint(20, 40)}" fill="{r.choice((p[5], p[3], p[5], p[4]))}" opacity=".9"/>' for _ in range(26))
	fall = "".join(f'<circle cx="{r.randint(60, 340)}" cy="{r.randint(250, 350)}" r="5"/>' for _ in range(9))
	return hills(r, p, 270) + f'<path d="M192 330q12-90-4-170h24q-8 90 12 170zM200 230l50-54 8 8-54 66zM196 214l-46-44-8 8 52 58z" fill="{p[2]}"/>{leaves}<g fill="{p[5]}">{fall}</g>'


def keys(r, p):
	w = "".join(f'<path d="M{i * 58 - 4} 250h54v160h-54z" fill="{p[4]}"/>' for i in range(8)) + "".join(f'<path d="M{i * 58 - 22} 250h34v88h-34z" fill="{p[2]}"/>' for i in r.choice(((1, 2, 4, 5, 6), (1, 2, 3, 5, 6), (1, 3, 4, 6, 7))))
	c = "".join(f'<circle cx="200" cy="250" r="{x}" fill="{f}"/>' for x, f in ((190, p[3]), (146, p[5]), (102, p[4]), (56, p[2])))
	return c + f'<path d="M0 250h400v150H0z" fill="{p[2]}"/>' + w


def snow(r, p):
	def fir(x, y, s): return f'<g transform="translate({x} {y}) scale({s})"><path d="M0-120l34 52H18l30 44H24l34 50H-58l34-50h-24l30-44h-16z" fill="{p[2]}"/><path d="M0-120l34 52H18l30 44H24l34 50H4z" fill="#000" opacity=".18"/></g>'
	f = "".join(f'<circle cx="{r.randint(0, 400)}" cy="{r.randint(0, 340)}" r="{r.choice((2, 3, 5))}"/>' for _ in range(44))
	return sun(r, p, r.randint(90, 310), 100, 44) + f'<path d="M0 280q110-60 220-20t180-10v160H0z" fill="{p[3]}"/>' + fir(r.randint(60, 110), 310, 1.3) + fir(r.randint(290, 340), 320, 1.5) + fir(r.randint(180, 220), 300, .9) + f'<path d="M0 326q130-46 240-12t160-8v100H0z" fill="{p[4]}"/><g fill="#fff">{f}</g>'


def balloon(r, p):
	def b(x, y, s, c, d): return f'<g transform="translate({x} {y}) scale({s})"><path d="M0-90a72 72 0 0 1 72 72q0 44-50 84h-44q-50-40-50-84a72 72 0 0 1 72-72z" fill="{c}"/><path d="M0-90q36 30 34 72 0 44-18 84h-32q-18-40-18-84-2-42 34-72z" fill="{d}"/><path d="M-18 66l4 22M18 66l-4 22" stroke="{p[2]}" stroke-width="3"/><path d="M-16 88h32v22h-32z" fill="{p[2]}"/></g>'
	return hills(r, p, 306) + b(r.randint(130, 170), 150, 1.15, p[5], p[4]) + b(r.randint(290, 320), 110, .6, p[3], p[4])


def window(r, p):
	v = r.randint(0, 1)
	return f'<path d="M0 0h400v400H0z" fill="{p[3]}"/><path d="M84 330V160a116 116 0 0 1 232 0v170z" fill="url(#s)"/>' + (f'<circle cx="244" cy="140" r="36" fill="{p[4]}"/>' if v else f'<path d="M84 330v-60q60-50 116-14t116-20v94z" fill="{p[5]}"/>') + f'<path d="M84 330V160a116 116 0 0 1 232 0v170M200 44v286M84 200h232" fill="none" stroke="{p[4]}" stroke-width="10"/><path d="M84 330 20 400h300l-4-70z" fill="{p[4]}" opacity=".25"/><path d="M60 326h280v20H60z" fill="{p[2]}"/><path d="M268 288h46l-6 40h-34z" fill="{p[5]}"/><path d="M290 288q-30-20-24-56 26 14 24 56zM292 288q26-24 30-50-30 8-30 50zM290 288q-6-40 6-70 14 36-6 70z" fill="{p[2]}"/>'


SCENES = {
	"lofi": (cup, window, umbrella, city, cassette, tree), "piano": (keys, window, flower, mountain, arcs, umbrella),
	"synth": (city, cassette, arcs, night, sea), "guitar": (tree, balloon, sea, flower, mountain), "dongque": (lotus, lantern, mountain, sea),
	"ngu": (night, balloon, sea, snow), "cafe": (cup, arcs, flower, window, city), "box": (balloon, night, flower, arcs), "ambient": (sea, mountain, night),
}
DARK = {city, night, lantern}
used = set()


def cover(i, id_, style, groups):
	r = random.Random("bia/" + id_)
	opts = (snow, window, night) if "giangsinh" in groups else SCENES[style]
	scene = opts[i % len(opts)]
	prefer = (4, 6, 9) if scene in DARK else range(len(PALS))
	pals = [k for k in prefer if (scene, k) not in used] or [k for k in range(len(PALS)) if (scene, k) not in used] or list(prefer)
	k = r.choice(pals)
	used.add((scene, k))
	p = PALS[k]
	return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400"><defs><linearGradient id="s" x2="0" y2="1"><stop stop-color="{p[0]}"/><stop offset="1" stop-color="{p[1]}"/></linearGradient></defs>'
		f'<path fill="url(#s)" d="M0 0h400v400H0z"/>{scene(r, p)}</svg>\n'), p[6]
