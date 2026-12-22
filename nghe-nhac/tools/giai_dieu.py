"""Giai điệu thuộc phạm vi công cộng, chép lại thành nốt.

Mỗi bài: (id, tên, tác giả, bộ sưu tập, phong cách phối, nhịp/phút, số phách một hợp âm, lấy đà, hợp âm, nốt)
"""
_CANON = ("E5:2 D5:2 C5:2 B4:2 A4:2 G4:2 A4:2 B4:2 C5:2 B4:2 A4:2 G4:2 F4:2 E4:2 F4:2 D4:2 "
	"C5 E5 G5 F5 E5 C5 E5 D5 C5 A4 C5 G4 F4 A4 G4 F4 E5:2 D5:2 C5:2 B4:2 A4:2 G4:2 A4:2 B4:2")
_ELISE = "E5:.5 D#5:.5 E5:.5 B4:.5 D5:.5 C5:.5 A4:1 -:.5 C4:.5 E4:.5 A4:.5 B4:1 -:.5 E4:.5 "
_SUS = "E4 G4 G4:1.5 A4:.5 G4 E4 C4:1.5 D4:.5 E4 E4 "
_TAN = "C5:.75 C5:.25 C5:1.5 D5:.5 E5:.75 E5:.25 E5:1.5 E5:.5 D5:.5 E5:.5 F5 B4 D5 C5 "
_LARGO = "E5:1.5 G5:.5 G5:2 E5:1.5 D5:.5 C5:2 D5:1.5 E5:.5 "
_MIN = "D5 G4:.5 A4:.5 B4:.5 C5:.5 D5 G4 G4 E5 C5:.5 D5:.5 E5:.5 F#5:.5 G5 G4 G4 C5 D5:.5 C5:.5 B4:.5 A4:.5 B4 C5:.5 B4:.5 A4:.5 G4:.5 "
_LUNE = "C4 C4 C4 D4 E4:2 D4:2 C4 E4 D4 D4 C4:4 "
_KING = "A4:.5 B4:.5 C5:.5 D5:.5 E5:.5 C5:.5 E5 D#5:.5 B4:.5 D#5 D5:.5 A#4:.5 D5 A4:.5 B4:.5 C5:.5 D5:.5 E5:.5 C5:.5 E5:.5 A5:.5 G5:.5 E5:.5 C5:.5 E5:.5 G5:2 "
_SWAN = "E5:2 A4:.5 B4:.5 C5:.5 D5:.5 E5:1.5 C5:.5 E5:1.5 C5:.5 E5:1.5 A4:.5 C5:.5 A4:.5 F4:.5 C5:.5 "
_BELL = "C5 B4:.5 C5:.5 A4 "
_GOD = "A4 E5 E5 D5 C5 B4 A4 G4 A4 B4 C5 D5 E5:3 "
_KAN = "C5:2 D5:.5 F5:.5 E5:.5 D5:.5 G5 G5 G5:.5 A5:.5 E5:.5 F5:.5 D5 D5 D5:.5 F5:.5 E5:.5 D5:.5 "

TUNES = [
	("canon-lofi", "Canon cung Rê, bản lo-fi", "Johann Pachelbel, khoảng 1680", "codien hoc", "lofi", 76, 2, 0, "C G Am Em F C F G " * 4, _CANON),
	("fur-elise", "Für Elise", "Ludwig van Beethoven, 1810", "codien", "piano", 132, 3, 1, "- Am E Am - Am E Am C G Am E - Am E Am",
		"E5:.5 D#5:.5 " + _ELISE + "G#4:.5 B4:.5 C5 -:.5 E4:.5 " + "E5:.5 D#5:.5 " + _ELISE + "C5:.5 B4:.5 A4 -:.5 B4:.5 C5:.5 D5:.5 E5:1.5 G4:.5 F5:.5 E5:.5 D5:1.5 F4:.5 E5:.5 D5:.5 C5:1.5 E4:.5 D5:.5 C5:.5 B4:2 E5:.5 D#5:.5 " + _ELISE + "C5:.5 B4:.5 A4:2"),
	("minuet-son", "Minuet cung Son", "Christian Petzold, 1725", "codien sang", "box", 116, 3, 0, "G G C G Am G D D G G C G C G D G", _MIN + "F#4 G4:.5 A4:.5 B4:.5 G4:.5 A4:3 " + _MIN + "A4 B4:.5 A4:.5 G4:.5 F#4:.5 G4:3"),
	("the-gioi-moi", "Largo, Từ thế giới mới", "Antonín Dvořák, 1893", "codien ngu", "ambient", 66, 4, 0, "C C G G C C G C Am Em Am Am Am Em Am G C C G C",
		_LARGO + "G5:1.5 E5:.5 D5:4 " + _LARGO + "D5:1.5 C5:.5 C5:4 " + "A5:1.5 C6:.5 C6:2 B5 G5 A5:2 A5 C6 B5 G5 A5:4 " * 2 + _LARGO + "D5:1.5 C5:.5 C5:4"),
	("ho-thien-nga", "Hồ thiên nga", "Pyotr Ilyich Tchaikovsky, 1876", "codien", "piano", 84, 4, 0, "Am Am F Am Am Am F Am", _SWAN + "A4:2.5 D5:.5 C5:.5 B4:.5 " + _SWAN + "A4:4"),
	("can-can", "Vũ điệu Can-can", "Jacques Offenbach, 1858", "codien sang", "guitar", 132, 4, 0, "C C G C C C G C", _KAN + "C5:.5 C6:.5 B5:.5 A5:.5 G5:.5 F5:.5 E5:.5 D5:.5 " + _KAN + "C5:.5 G5:.5 D5:.5 E5:.5 C5:2"),
	("vua-nui", "Trong hang vua núi, bản synth", "Edvard Grieg, 1875", "codien pho", "synth", 112, 4, 0, "Am - Am C " * 2, _KING * 2),
	("ban-mai", "Buổi sớm", "Edvard Grieg, 1875", "codien sang", "piano", 150, 6, 0, "C C Am C " * 2, "G5 E5 D5 C5 D5 E5 G5 E5 D5 C5 D5:.5 E5:.5 D5:.5 E5:.5 G5 E5 G5 A5 E5 A5 G5 E5 D5 C5:3 " * 2),
	("gymnopedie", "Gymnopédie số 1", "Erik Satie, 1888", "codien hoc mua", "piano", 72, 3, 0, "Gmaj7 Dmaj7 " * 8, "-:12 " + "-:1 F#5 A5 G5 F#5 C#5 B4 C#5 D5 A4:3 F#4:6 " + "-:1 F#5 A5 G5 F#5 C#5 B4 C#5 D5 A4:3 F#4:6"),
	("danube-xanh", "Dòng Danube xanh", "Johann Strauss II, 1866", "codien", "box", 144, 3, 1, "C C C C C C G G G G G G G G C C",
		"C4 C4 E4 G4 G4:2 G5 G5:2 E5 E5:2 C4 C4 E4 G4 G4:2 G5 G5:2 F5 F5:2 B3 B3 D4 A4 A4:2 A5 A5:2 F5 F5:2 B3 B3 D4 A4 A4:2 A5 A5:2 E5 E5:2"),
	("haydn-bat-ngo", "Giao hưởng Bất ngờ", "Joseph Haydn, 1791", "codien hoc", "cafe", 88, 4, 0, "C G C G " * 2, "C4 C4 E4 E4 G4 G4 E4:2 F4 F4 D4 D4 B3 B3 G3:2 C4 C4 E4 E4 G4 G4 E4:2 C5 C5 F#4 F#4 G4:2 -:2 ".replace("4 ", "4:.5 ").replace("3 ", "3:.5 ").replace("C5 ", "C5:.5 ").replace(":2 ", ":1 ") * 2),
	("jesu-niem-vui", "Jesu, niềm vui của lòng người", "Johann Sebastian Bach, 1723", "codien sang", "guitar", 210, 3, 0, "G G D G Em G C G D D D D G G D G Em G C G G G D G",
		"-:1 G4 A4 B4 D5 C5 C5 E5 D5 D5 G5 F#5 G5 D5 B4 G4 A4 B4 C5 D5 E5 D5 C5 B4 A4 B4 G4 F#4 G4 A4 D4 F#4 A4 C5 B4 A4 B4 G4 A4 B4 D5 C5 C5 E5 D5 D5 G5 F#5 G5 D5 B4 G4 A4 B4 E4 D5 C5 B4 A4 G4 D4 G4 F#4 G4:9"),
	("greensleeves", "Greensleeves", "Dân ca Anh, thế kỷ 16", "danca ngu", "guitar", 132, 3, 1, "Am C G Em Am F E E Am C G Em Am E Am Am C C G Em Am F E E C C G Em Am E Am Am",
		"A4 C5:2 D5 E5:1.5 F5:.5 E5 D5:2 B4 G4:1.5 A4:.5 B4 C5:2 A4 A4:1.5 G#4:.5 A4 B4:2 G#4 E4:2 A4 C5:2 D5 E5:1.5 F5:.5 E5 D5:2 B4 G4:1.5 A4:.5 B4 C5:1.5 B4:.5 A4 G#4:1.5 F#4:.5 G#4 A4:3 A4:3 "
		"G5:3 G5:1.5 F#5:.5 E5 D5:2 B4 G4:1.5 A4:.5 B4 C5:2 A4 A4:1.5 G#4:.5 A4 B4:2 G#4 E4:3 G5:3 G5:1.5 F#5:.5 E5 D5:2 B4 G4:1.5 A4:.5 B4 C5:1.5 B4:.5 A4 G#4:1.5 F#4:.5 G#4 A4:3 A4:2"),
	("amazing-grace", "Amazing Grace", "Giai điệu New Britain, 1829", "danca ngu", "ambient", 80, 3, 1, "C C F C C C G G C C F C Am G C C",
		"G4 C5:2 E5:.5 C5:.5 E5:2 D5 C5:2 A4 G4:2 G4 C5:2 E5:.5 C5:.5 E5:2 D5 G5:3 G5:2 E5 G5:2 E5:.5 C5:.5 E5:2 D5 C5:2 A4 G4:2 G4 C5:2 E5:.5 C5:.5 E5:2 D5 C5:3 C5:2"),
	("auld-lang-syne", "Auld Lang Syne", "Dân ca Scotland, thế kỷ 18", "danca giangsinh", "guitar", 88, 4, 1, "C G C F C G F C C G C F C G F C",
		"G4 C5:1.5 C5:.5 C5 E5 D5:1.5 C5:.5 D5 E5 C5:1.5 C5:.5 E5 G5 A5:3 A5 G5:1.5 E5:.5 E5 C5 D5:1.5 C5:.5 D5 E5 C5:1.5 A4:.5 A4 G4 C5:3 A5 G5:1.5 E5:.5 E5 C5 D5:1.5 C5:.5 D5 A5 G5:1.5 E5:.5 E5 G5 A5:3 A5 G5:1.5 E5:.5 E5 C5 D5:1.5 C5:.5 D5 E5 C5:1.5 A4:.5 A4 G4 C5:3"),
	("ru-con-brahms", "Khúc hát ru", "Johannes Brahms, 1868", "codien ngu", "box", 84, 3, 1, "C C F C G G G C F C F C F C G C",
		"E4:.5 E4:.5 G4:1.5 E4:.5 E4 G4:2 E4:.5 G4:.5 C5 B4:1.5 A4:.5 A4 G4 D4:.5 E4:.5 F4 D4 D4:.5 E4:.5 F4:2 D4:.5 F4:.5 B4:.5 A4:.5 G4 B4 C5:2 C4:.5 C4:.5 C5:2 A4:.5 F4:.5 G4:2 E4:.5 C4:.5 F4 G4 A4 G4:2 C4:.5 C4:.5 C5:2 A4:.5 F4:.5 G4:2 E4:.5 C4:.5 F4 E4 D4 C4:2"),
	("arirang", "Arirang", "Dân ca Hàn Quốc", "danca dongque", "dongque", 88, 3, 0, "C C Am C C Am F C C C Am C C Am F C",
		"G4:1.5 A4:.5 G4:.5 A4:.5 C5:1.5 D5:.5 C5:.5 D5:.5 E5 D5:.5 E5:.5 C5:.5 A4:.5 G4:1.5 A4:.5 G4:.5 A4:.5 C5:1.5 D5:.5 C5:.5 D5:.5 E5:.5 D5:.5 C5:.5 A4:.5 G4:.5 A4:.5 C5:1.5 D5:.5 C5 C5:3 G5:2 G5 G5 E5 D5 E5 D5:.5 E5:.5 C5:.5 A4:.5 G4:1.5 A4:.5 G4:.5 A4:.5 C5:1.5 D5:.5 C5:.5 D5:.5 E5:.5 D5:.5 C5:.5 A4:.5 G4:.5 A4:.5 C5:1.5 D5:.5 C5 C5:3"),
	("sakura", "Sakura", "Dân ca Nhật Bản", "danca dongque", "dongque", 72, 4, 0, "Am Am Am F Am E Am F Am E Am Am F Am",
		"A4 A4 B4:2 A4 A4 B4:2 " + "A4 B4 C5 B4 A4 B4:.5 A4:.5 F4:2 E4 C4 E4 F4 E4 E4:.5 C4:.5 B3:2 " * 2 + "A4 A4 B4:2 A4 A4 B4:2 E4 F4 B4:.5 A4:.5 F4 E4:4"),
	("khi-cac-thanh", "When the Saints", "Dân ca Mỹ, thế kỷ 19", "danca cafe", "cafe", 126, 4, 3, "C C C C C C G G C C F F C G C C",
		"C4 E4 F4 G4:4 -:1 C4 E4 F4 G4:4 -:1 C4 E4 F4 G4:2 E4:2 C4:2 E4:2 D4:4 -:1 E4 E4 D4 C4:3 C4 E4:2 G4:2 G4 F4:3 -:2 E4 F4 G4:2 E4:2 C4:2 D4:2 C4:4 -:1"),
	("oh-susanna", "Oh! Susanna", "Stephen Foster, 1848", "danca sang", "guitar", 116, 4, 1, "C C C G C C G C F F C G C C G C",
		"C4:.5 D4:.5 " + _SUS + "D4 C4 D4:3 C4:.5 D4:.5 " + _SUS + "D4 D4 C4:4 F4:2 F4:2 A4 A4:2 A4 G4 G4 E4 C4 D4:3 C4:.5 D4:.5 " + _SUS + "D4 D4 C4:3"),
	("cau-london", "Cầu London", "Đồng dao Anh", "danca ngu", "box", 108, 4, 0, "C C G C C C G C", "G4:1.5 A4:.5 G4 F4 E4 F4 G4:2 D4 E4 F4:2 E4 F4 G4:2 G4:1.5 A4:.5 G4 F4 E4 F4 G4:2 D4:2 G4:2 E4 C4:3"),
	("cheo-thuyen", "Chèo thuyền", "Đồng dao Mỹ, 1852", "danca ngu", "box", 168, 6, 0, "C C C C C C G C", "C4:3 C4:3 C4:2 D4 E4:3 E4:2 D4 E4:2 F4 G4:6 C5 C5 C5 G4 G4 G4 E4 E4 E4 C4 C4 C4 G4:2 F4 E4:2 D4 C4:6"),
	("duoi-anh-trang", "Dưới ánh trăng", "Dân ca Pháp, thế kỷ 18", "danca cafe", "cafe", 104, 4, 0, "C C G C C C G C Dm Am G G C C G C", _LUNE * 2 + "D4 D4 D4 D4 A3:2 A3:2 D4 C4 B3 A3 G3:4 " + _LUNE),
	("ngoi-sao-nho", "Ngôi sao nhỏ", "Giai điệu Pháp, 1761", "danca ngu", "box", 92, 2, 0, "C C F C F C G C C F C G C F C G C C F C F C G C",
		"C4 C4 G4 G4 A4 A4 G4:2 F4 F4 E4 E4 D4 D4 C4:2 " + "G4 G4 F4 F4 E4 E4 D4:2 " * 2 + "C4 C4 G4 G4 A4 A4 G4:2 F4 F4 E4 E4 D4 D4 C4:2"),
	("frere-jacques", "Frère Jacques", "Đồng dao Pháp, thế kỷ 18", "danca hoc", "lofi", 84, 4, 0, "Cmaj7 Am7 Cmaj7 Am7 Fmaj7 Cmaj7 G7 Cmaj7", "C4 D4 E4 C4 " * 2 + "E4 F4 G4:2 " * 2 + "G4:.5 A4:.5 G4:.5 F4:.5 E4 C4 " * 2 + "C4 G3 C4:2 " * 2),
	("jingle-bells", "Jingle Bells", "James Lord Pierpont, 1857", "giangsinh", "box", 120, 4, 0, "C C C C F C G G C C C C F C G C",
		"E4 E4 E4:2 E4 E4 E4:2 E4 G4 C4:1.5 D4:.5 E4:4 F4 F4 F4:1.5 F4:.5 F4 E4 E4 E4:.5 E4:.5 E4 D4 D4 E4 D4:2 G4:2 E4 E4 E4:2 E4 E4 E4:2 E4 G4 C4:1.5 D4:.5 E4:4 F4 F4 F4:1.5 F4:.5 F4 E4 E4 E4:.5 E4:.5 G4 G4 F4 D4 C4:4"),
	("chuc-giang-sinh", "We Wish You a Merry Christmas", "Dân ca Anh", "giangsinh", "guitar", 132, 3, 1, "C F D G E Am G C C G Am G C C G C",
		"G4 C5 C5:.5 D5:.5 C5:.5 B4:.5 A4 A4 A4 D5 D5:.5 E5:.5 D5:.5 C5:.5 B4 G4 G4 E5 E5:.5 F5:.5 E5:.5 D5:.5 C5 A4 G4:.5 G4:.5 A4 D5 B4 C5:2 G4 C5 C5 C5 B4:2 B4 C5 B4 A4 G4:2 D5 E5 D5 C5 G5 G4 G4:.5 G4:.5 A4 D5 B4 C5:2"),
	("niem-vui-tran-the", "Joy to the World", "Lowell Mason, 1839", "giangsinh", "piano", 84, 2, 0, "C C G C F G C C C C C C C G G C C G C C",
		"C5 B4:.75 A4:.25 G4:1.5 F4:.5 E4 D4 C4:1.5 G4:.5 A4:1.5 A4:.5 B4:1.5 B4:.5 C5:1.5 C5:.5 C5:.5 B4:.5 A4:.5 G4:.5 G4:.75 F4:.25 E4:.5 C5:.5 C5:.5 B4:.5 A4:.5 G4:.5 G4:.75 F4:.25 E4:.5 E4:.5 E4:.5 E4:.5 E4:.5 E4:.25 F4:.25 G4:1.5 F4:.25 E4:.25 D4:.5 D4:.5 D4:.5 D4:.25 E4:.25 F4:1.5 E4:.25 D4:.25 C4:.5 C5 A4:.5 G4:.75 F4:.25 E4:.5 F4:.5 E4 D4 C4:2 -:2"),
	("deck-the-halls", "Deck the Halls", "Giai điệu xứ Wales, thế kỷ 16", "giangsinh", "cafe", 132, 4, 0, "C C G C C C G C G C G G C C F C",
		"G4:1.5 F4:.5 E4 D4 C4 D4 E4 C4 D4:.5 E4:.5 F4:.5 D4:.5 E4:1.5 D4:.5 C4 B3 C4:2 " * 2 + "D4:1.5 E4:.5 F4 D4 E4:1.5 F4:.5 G4 D4 E4:.5 F#4:.5 G4 A4:.5 B4:.5 C5 B4 A4 G4:2 G4:1.5 F4:.5 E4 D4 C4 D4 E4 C4 A4:.5 A4:.5 A4:.5 A4:.5 G4:1.5 F4:.5 E4 D4 C4:2"),
	("cay-thong", "O Tannenbaum", "Dân ca Đức, thế kỷ 16", "giangsinh ngu", "piano", 92, 3, 1, "C C G C C C G C C F G C C C G C",
		"G4 " + _TAN + "G4 " + _TAN + "-:.5 G5:.5 G5:.5 E5:.5 A5:1.5 G5:.5 G5:.5 F5:.5 F5:1.5 F5:.5 F5:.5 D5:.5 G5:1.5 F5:.5 F5:.5 E5:.5 E5 G4 " + _TAN),
	("adeste-fideles", "Adeste Fideles", "John Francis Wade, 1751", "giangsinh", "ambient", 96, 4, 1, "C G C C Am G D G C F Am G C C C C G G G C",
		"C5 C5:2 G4 C5 D5:2 G4:2 E5 D5 E5 F5 E5:2 D5 C5 C5:2 B4 A4 B4 C5 D5 E5 B4:2 A4:1.5 G4:.5 G4:4 G5:2 F5 E5 F5:2 E5:2 D5 E5 C5 D5 B4:1.5 A4:.5 G4 C5 C5 B4 C5 D5 C5:2 G4 E5 E5 D5 E5 F5 E5:2 D5 E5 F5 E5 D5 C5 B4:2 C5 F5 E5:2 D5:1.5 C5:.5 C5:3"),
	("god-rest-ye", "God Rest Ye Merry", "Dân ca Anh, thế kỷ 16", "giangsinh", "lofi", 88, 4, 1, "Am Am F E Am Am F E Dm C Am G C E Am G C E Am",
		"A4 " + _GOD + "A4 " + _GOD + "E5 F5 D5 E5 F5 G5 A5 E5 D5 C5 A4 B4 C5 D5:2 C5 D5 E5:2 F5 E5 E5 D5 C5 B4 A4:2 C5:.5 B4:.5 A4 D5:2 C5 D5 E5 F5 G5 A5 E5 D5 C5 B4 A4:3"),
	("carol-of-the-bells", "Carol of the Bells", "Mykola Leontovych, 1916", "giangsinh pho", "synth", 150, 3, 0, "Am Am G G F F E E " * 2, _BELL * 16),
]
