
# Steno Engine — Rule-based phonetic translation + spelling correction

STENO_KEYS = [
    "#",
    "S-", "T-", "K-", "P-", "W-", "H-", "R-",
    "A", "O",
    "*",
    "-E", "-U",
    "-F", "-R", "-P", "-B", "-L", "-G", "-T", "-S", "-D", "-Z"
]

# --- Left-hand consonant combos → onset sounds ---
LEFT_MAP = {
    "S": "s",
    "T": "t",
    "K": "k",
    "P": "p",
    "W": "w",
    "H": "h",
    "R": "r",
    "ST": "st",
    "SK": "sk",
    "SP": "sp",
    "SW": "sw",
    "SH": "sh",
    "TK": "d",
    "TP": "f",
    "TPH": "n",
    "TKP": "g",
    "TKPW": "g",
    "PW": "b",
    "PH": "m",
    "KW": "qu",
    "KR": "cr",
    "KP": "x",
    "HR": "l",
    "WR": "wr",
    "SR": "v",
    "SKW": "j",
    "SKWR": "j",
    "STKPW": "z",
    "KH": "ch",
    "THR": "thr",
    "STR": "str",
    "SPR": "spr",
    "SKR": "scr",
    "TR": "tr",
    "PR": "pr",
    "KPR": "compr",
    "TWR": "tw",
}

# --- Vowel combos → vowel sounds ---
# Short vowels: single key (or EU for short I)
# Long vowels: add the opposite hand's vowels
# Diphthongs: special combos
# Spelling differentiators: AO, AE for specific spellings
VOWEL_MAP = {
    # Short vowels
    "A": "a",           # mat, ant
    "O": "o",           # got, pocket
    "E": "e",           # let, fed
    "U": "u",           # grump, bull
    "EU": "i",          # grip, pit (short I)

    # Long vowels (add opposite hand's vowels)
    "AEU": "ay",        # grape, hay (long A)
    "AOE": "ee",        # free (long E)
    "AOU": "ue",        # glue, pure, rule (long OO/U)
    "AOEU": "iy",       # pipe, eye (long I)
    "OE": "oh",         # show, joe (long O)

    # Diphthongs
    "OEU": "oy",        # toy, joy
    "AU": "aw",         # bought, faun, all
    "OU": "ow",         # how, mound

    # Spelling differentiators
    "AO": "oo",         # spelling "oo" or "oa" (e.g. boot, boat)
    "AE": "ea",         # spelling "ea" or "ae" (e.g. beat, meal)
}

# --- Right-hand consonant combos → coda sounds ---
RIGHT_MAP = {
    "F": "f",
    "R": "r",
    "P": "p",
    "B": "b",
    "L": "l",
    "G": "g",
    "T": "t",
    "S": "s",
    "D": "d",
    "Z": "z",
    "FP": "ch",
    "FB": "v",
    "FT": "ft",
    "FS": "fs",
    "RB": "sh",
    "RBG": "rk",
    "RP": "rp",
    "RPB": "rn",
    "RT": "rt",
    "RS": "rs",
    "RD": "rd",
    "RL": "rl",
    "PB": "n",
    "PL": "m",
    "PBG": "ng",
    "PBLG": "dge",
    "PBGS": "ngs",
    "PBT": "nt",
    "PBTS": "nts",
    "PBD": "nd",
    "BG": "ck",
    "BGS": "x",
    "BGD": "cked",
    "BS": "bs",
    "LG": "lk",
    "LT": "lt",
    "LTS": "lts",
    "LS": "ls",
    "LD": "ld",
    "GT": "ght",
    "GS": "tion",
    "GZ": "gs",
    "GD": "ged",
    "TS": "ts",
    "TD": "ted",
    "SD": "zd",
    "FL": "fl",
    "FR": "fr",
    "FRS": "frs",
    "FRB": "sh",
    "FRP": "mp",
    "RPL": "rm",
    "PLT": "ment",
    "RBD": "shed",
}

# ----------------------------------------------------------------
# SPELLING CORRECTIONS — three layers
# ----------------------------------------------------------------

# Layer 1: Direct phonetic→spelling overrides (irregular words).
# This is the "tiny exceptions table". ~300 entries covers the most
# common irregular English words while using almost no memory.
SPELLING_FIXES = {
    # --- Phonetic output → correct spelling ---

    # ===== LONG A (AEU → "ay") =====
    "ay": "a",
    "ayt": "ate",
    "ays": "ace",
    "ayd": "aid",
    "aym": "aim",
    "kayp": "cape",
    "kayk": "cake",
    "kays": "case",
    "kayn": "cane",
    "kayr": "care",
    "kayv": "cave",
    "kaym": "came",
    "tayl": "tale",
    "taym": "tame",
    "tayp": "tape",
    "tayk": "take",
    "dayt": "date",
    "dayrd": "dared",
    "fayk": "fake",
    "fays": "face",
    "fayd": "fade",
    "faym": "fame",
    "fayt": "fate",
    "gayt": "gate",
    "gaym": "game",
    "gayz": "gaze",
    "hayt": "hate",
    "hays": "haze",
    "layk": "lake",
    "layn": "lane",
    "layt": "late",
    "lays": "lace",
    "mays": "mace",
    "mayd": "made",
    "mayk": "make",
    "mayt": "mate",
    "naym": "name",
    "pays": "pace",
    "payj": "page",
    "payn": "pain",
    "payl": "pale",
    "payd": "paid",
    "rayt": "rate",
    "rays": "race",
    "rayz": "raise",
    "sayf": "safe",
    "sayl": "sale",
    "saym": "same",
    "sayv": "save",
    "ways": "ways",
    "wayk": "wake",
    "wayv": "wave",
    "playn": "plain",
    "plays": "place",
    "playt": "plate",

    # ===== LONG E (AOE → "ee") =====
    "ee": "he",
    "eed": "he'd",
    "eef": "reef",
    "eek": "reek",
    "beet": "beat",
    "beef": "beef",
    "been": "been",
    "beer": "beer",
    "deep": "deep",
    "deer": "deer",
    "feed": "feed",
    "feel": "feel",
    "feet": "feet",
    "free": "free",
    "gee": "gee",
    "green": "green",
    "heel": "heel",
    "keep": "keep",
    "keen": "keen",
    "leed": "lead",
    "meer": "mere",
    "need": "need",
    "peel": "peel",
    "peek": "peek",
    "reed": "read",
    "reef": "reef",
    "seed": "seed",
    "seek": "seek",
    "seem": "seem",
    "seen": "seen",
    "sheep": "sheep",
    "sheet": "sheet",
    "sleep": "sleep",
    "speed": "speed",
    "steel": "steel",
    "steer": "steer",
    "sweet": "sweet",
    "tee": "tea",
    "teem": "team",
    "tree": "tree",
    "wee": "we",
    "weed": "weed",
    "week": "week",

    # ===== LONG I (AOEU → "iy") =====
    "iy": "I",
    "iyd": "I'd",
    "iym": "I'm",
    "iyl": "I'll",
    "biyt": "bite",
    "biyk": "bike",
    "diyd": "died",
    "diyr": "dire",
    "diyn": "dine",
    "fiyr": "fire",
    "fiynd": "find",
    "fiyn": "fine",
    "fiyv": "five",
    "fiyght": "fight",
    "hiyd": "hide",
    "hiyr": "hire",
    "hiyght": "height",
    "hiyk": "hike",
    "kiyd": "kind",
    "kiyt": "kite",
    "liyd": "lied",
    "liyf": "life",
    "liyght": "light",
    "liyk": "like",
    "liyn": "line",
    "liyv": "live",
    "miyd": "mind",
    "miyn": "mine",
    "miyght": "might",
    "miyl": "mile",
    "niyght": "night",
    "niyn": "nine",
    "niys": "nice",
    "piyn": "pine",
    "piyr": "pier",
    "priy": "pry",
    "priys": "price",
    "priyd": "pride",
    "riyd": "ride",
    "riyght": "right",
    "riys": "rice",
    "riyz": "rise",
    "siyd": "side",
    "siyn": "sign",
    "siyz": "size",
    "siyght": "sight",
    "sliyd": "slide",
    "smiyl": "smile",
    "striyd": "stride",
    "striyk": "strike",
    "tiyd": "tide",
    "tiyght": "tight",
    "tiym": "time",
    "triyd": "tried",
    "viyn": "vine",
    "wiyd": "wide",
    "wiyn": "wine",
    "wiyr": "wire",
    "wiys": "wise",
    "wiyght": "white",
    "wriy": "wry",
    "wriyt": "write",

    # ===== LONG O (OE → "oh") =====
    "oh": "oh",
    "bohn": "bone",
    "bohlt": "bolt",
    "dohn": "done",
    "goh": "go",
    "goht": "goat",
    "gohn": "gone",
    "hoh": "hoe",
    "hohm": "home",
    "hohl": "hole",
    "hohp": "hope",
    "joht": "joke",
    "lohn": "lone",
    "lohng": "long",
    "mohr": "more",
    "mohst": "most",
    "noh": "no",
    "nohn": "none",
    "noht": "note",
    "ohld": "old",
    "ohn": "own",
    "ohnlee": "only",
    "ohp": "open",
    "ohvr": "over",
    "pohl": "pole",
    "roht": "wrote",
    "rohl": "role",
    "rohd": "road",
    "rohp": "rope",
    "rohs": "rose",
    "soh": "so",
    "sohl": "sole",
    "stohn": "stone",
    "stohr": "store",
    "toh": "toe",
    "tohn": "tone",
    "voh": "vote",
    "woh": "woe",
    "woht": "wrote",
    "shoh": "show",
    "shohr": "shore",

    # ===== LONG OO (AOU → "oo") =====
    "oo": "to",
    "ood": "food",
    "oom": "room",
    "oon": "moon",
    "ool": "pool",
    "oot": "boot",
    "boo": "blue",
    "bool": "pool",
    "boom": "bloom",
    "boot": "boot",
    "kool": "cool",
    "fool": "fool",
    "moo": "moo",
    "moon": "moon",
    "mood": "mood",
    "noon": "noon",
    "proof": "proof",
    "rool": "rule",
    "room": "room",
    "root": "root",
    "skool": "school",
    "smooth": "smooth",
    "soon": "soon",
    "tool": "tool",
    "too": "too",
    "troo": "true",
    "zoo": "zoo",

    # ===== LONG OO/U (AOU → "ue") =====
    "ue": "you",
    "bue": "blue",
    "bued": "brewed",
    "dued": "dude",
    "due": "due",
    "fuel": "fuel",
    "glue": "glue",
    "gruen": "prune",
    "kuel": "cool",
    "kueb": "cube",
    "kuet": "cute",
    "lue": "lieu",
    "mue": "moo",
    "mued": "mood",
    "muen": "moon",
    "muev": "move",
    "nue": "new",
    "nuen": "noon",
    "pue": "pooh",
    "puel": "pool",
    "puem": "room",
    "puer": "pure",
    "puef": "proof",
    "ruem": "room",
    "ruel": "rule",
    "ruet": "root",
    "skuel": "school",
    "sue": "sue",
    "suen": "soon",
    "true": "true",
    "tue": "two",
    "tuel": "tool",
    "zue": "zoo",

    # ===== DIPHTHONGS =====
    # OEU → "oy"
    "boy": "boy",
    "joy": "joy",
    "toy": "toy",
    "joyn": "join",
    "koyn": "coin",
    "noyz": "noise",
    "poyt": "point",
    "voyd": "void",
    "voyse": "voice",
    "choyce": "choice",
    "oyl": "oil",

    # AU → "aw"
    "aw": "all",
    "awl": "all",
    "awf": "off",
    "awft": "oft",
    "bawl": "ball",
    "bawt": "bought",
    "kawl": "call",
    "kawt": "caught",
    "drawt": "drought",
    "fawl": "fall",
    "fawlt": "fault",
    "fawn": "fawn",
    "hawl": "hall",
    "lawt": "lot",
    "mawl": "mall",
    "pawz": "pause",
    "sawt": "salt",
    "smawl": "small",
    "tawl": "tall",
    "wawl": "wall",
    "wawk": "walk",
    "wawt": "water",

    # OU → "ow"
    "ow": "ow",
    "owt": "out",
    "ownd": "owned",
    "bown": "brown",
    "bownd": "bound",
    "bowt": "bout",
    "kownt": "count",
    "down": "down",
    "fownd": "found",
    "grownd": "ground",
    "how": "how",
    "howr": "hour",
    "hows": "house",
    "lowd": "loud",
    "mownd": "mound",
    "mows": "mouse",
    "now": "now",
    "owt": "out",
    "powr": "power",
    "rownd": "round",
    "showt": "shout",
    "sownd": "sound",
    "sowth": "south",
    "town": "town",
    "wow": "wow",

    # ===== SPELLING DIFFERENTIATORS =====
    # AO → "oo" for "oo"/"oa" spellings (same output as AOU, context differs)
    # AE → "ea" for "ea"/"ae" spellings
    "ead": "ead",
    "eat": "eat",
    "ear": "ear",
    "ea": "ea",

    # ===== K → C words =====
    "kat": "cat",
    "kats": "cats",
    "kar": "car",
    "kars": "cars",
    "kard": "card",
    "kut": "cut",
    "kup": "cup",
    "kold": "cold",
    "kool": "cool",
    "kum": "come",
    "kor": "core",
    "korn": "corn",
    "kort": "court",
    "kost": "cost",
    "kount": "count",
    "kity": "city",
    "klose": "close",
    "kleer": "clear",
    "klass": "class",
    "klok": "clock",
    "koat": "coat",
    "kamp": "camp",
    "kayk": "cake",
    "kawl": "call",
    "kalm": "calm",
    "kayr": "care",
    "kays": "case",
    "kawz": "cause",

    # ===== Common words =====
    "thee": "the",
    "ov": "of",
    "iz": "is",
    "wuz": "was",
    "shee": "she",
    "thay": "they",
    "mee": "me",
    "hiz": "his",
    "hur": "her",
    "owr": "our",
    "yoo": "you",
    "yor": "your",
    "ar": "are",
    "wer": "were",
    "doo": "do",
    "duz": "does",
    "hav": "have",
    "haz": "has",
    "had": "had",
    "kan": "can",
    "kood": "could",
    "shood": "should",
    "wood": "would",
    "wil": "will",
    "shal": "shall",
    "mai": "may",
    "mut": "must",
    "not": "not",
    "wich": "which",
    "thair": "their",
    "thare": "there",
    "whut": "what",
    "wen": "when",
    "hoo": "who",
    "hou": "how",
    "noo": "new",
    "noe": "know",
    "noen": "known",
    "sed": "said",
    "ses": "says",
    "gon": "gone",
    "dun": "done",
    "wun": "one",
    "thru": "through",
    "tho": "though",
    "thot": "thought",
    "enuf": "enough",
    "ruf": "rough",
    "tuf": "tough",
    "kof": "cough",
    "laf": "laugh",
    "peepl": "people",
    "befor": "before",
    "becuz": "because",
    "aftur": "after",
    "olso": "also",
    "giv": "give",
    "liv": "live",
    "luv": "love",
    "muv": "move",
    "sum": "some",
    "wurk": "work",
    "wurd": "word",
    "wurld": "world",
    "gurl": "girl",
    "furst": "first",
    "turn": "turn",
    "burn": "burn",
    "lurn": "learn",
    "muther": "mother",
    "uther": "other",
    "bruther": "brother",
    "wawter": "water",

    # Right-hand "ck" → common words
    "bak": "back",
    "blak": "black",
    "trak": "track",
    "stak": "stack",
    "pik": "pick",
    "kik": "kick",
    "stik": "stick",
    "thik": "thick",
    "kwik": "quick",
    "sik": "sick",
    "trik": "trick",
    "rok": "rock",
    "lok": "lock",
    "sok": "sock",
    "nok": "knock",
    "shok": "shock",
    "stok": "stock",
    "duk": "duck",
    "luk": "luck",
    "stuk": "stuck",
    "truk": "truck",
    "chek": "check",
    "dek": "deck",
    "nek": "neck",
    "rek": "wreck",
}

# Layer 2: Orthographic rewrite rules applied in order.
# Each rule is (pattern, replacement). Applied to the raw phonetic output.
ORTHO_RULES = [
    # Double-vowel smoothing
    ("eee", "ee"),
    ("ooo", "oo"),
    ("iii", "i"),
    # "shun" → "tion"
    ("shun", "tion"),
    ("shon", "tion"),
    # "zhun" → "sion"
    ("zhun", "sion"),
    # aw → au in some positions
    ("awtion", "aution"),
    # "igh" pattern
    ("igt", "ight"),
    # double letters cleanup
    ("bb", "b"),
    ("gg", "g"),
    ("pp", "p"),
]

# Layer 3: Soundex-like fuzzy matching for remaining misses.
# We pre-build a tiny lookup of common words keyed by a simplified
# phonetic hash so we can catch near-misses.

COMMON_WORDS = [
    "the", "be", "to", "of", "and", "a", "in", "that", "have", "it",
    "for", "not", "on", "with", "he", "as", "you", "do", "at", "this",
    "but", "his", "by", "from", "they", "we", "say", "her", "she", "or",
    "an", "will", "my", "one", "all", "would", "there", "their", "what",
    "so", "up", "out", "if", "about", "who", "get", "which", "go", "me",
    "when", "make", "can", "like", "time", "no", "just", "him", "know",
    "take", "people", "into", "year", "your", "good", "some", "could",
    "them", "see", "other", "than", "then", "now", "look", "only", "come",
    "its", "over", "think", "also", "back", "after", "use", "two", "how",
    "our", "work", "first", "well", "way", "even", "new", "want", "because",
    "any", "these", "give", "day", "most", "us", "great", "help", "through",
    "much", "before", "should", "still", "each", "tell", "does", "must",
    "hand", "here", "thing", "many", "right", "still", "find", "long",
    "down", "world", "life", "head", "stand", "own", "place", "end",
    "show", "try", "ask", "men", "run", "move", "live", "big", "high",
    "every", "name", "turn", "start", "might", "home", "small", "set",
    "keep", "let", "begin", "girl", "point", "kind", "read", "land",
    "close", "door", "open", "left", "last", "next", "hard", "both",
    "under", "never", "old", "while", "water", "house", "light", "part",
    "city", "eye", "play", "put", "stop", "between", "children", "side",
    "few", "car", "night", "walk", "white", "sea", "room", "mother",
    "area", "money", "story", "young", "fact", "month", "lot", "school",
    "father", "group", "food", "book", "love", "cat", "dog", "fish",
    "man", "cut", "hot", "cold", "fast", "slow", "run", "sit", "eat",
    "red", "bed", "pen", "top", "map", "cup", "fun", "sun", "hat",
    "bat", "mat", "rat", "sat", "fat", "fit", "hit", "bit", "kit",
    "lip", "tip", "rip", "dip", "sip", "hip", "log", "fog", "jog",
    "hop", "mop", "pop", "pot", "lot", "got", "dot", "rot", "hut",
    "nut", "but", "gut", "bug", "rug", "mug", "hug", "dug", "tug",
]


def _phonetic_hash(word: str) -> str:
    """Create a simple phonetic hash for fuzzy matching.
    Strips doubled consonants, normalizes vowels, keeps structure."""
    w = word.lower().strip()
    # Normalize common letter groups
    replacements = [
        ("ph", "f"), ("gh", ""), ("ck", "k"), ("wr", "r"),
        ("kn", "n"), ("gn", "n"), ("wh", "w"), ("qu", "kw"),
        ("tion", "shun"), ("sion", "shun"), ("ght", "t"),
        ("ough", "of"), ("ould", "ood"), ("igh", "i"),
        ("ce", "se"), ("ci", "si"), ("cy", "sy"),
        ("ee", "e"), ("oo", "u"), ("ea", "e"),
        ("ou", "ow"), ("oi", "oy"),
    ]
    for old, new in replacements:
        w = w.replace(old, new)
    # Normalize c → k (c and k are the same sound)
    w = w.replace("c", "k")
    # Normalize x → ks
    w = w.replace("x", "ks")
    # Remove doubled consonants
    result = []
    for ch in w:
        if result and ch == result[-1] and ch not in "aeiou":
            continue
        result.append(ch)
    return "".join(result)


# Build the fuzzy lookup table at startup
_FUZZY_TABLE: dict[str, str] = {}
for _w in COMMON_WORDS:
    _h = _phonetic_hash(_w)
    if _h not in _FUZZY_TABLE:
        _FUZZY_TABLE[_h] = _w


def binary_to_keys(binary_input: str) -> dict:
    """Parse 23-bit binary into left, vowel, right key groups + flags."""
    if len(binary_input) != 23:
        raise ValueError(f"Expected 23 binary digits, got {len(binary_input)}")

    result = {"number": False, "left": "", "vowels": "", "star": False, "right": ""}

    # Use UNIQUE labels to avoid ambiguity between left and right hand keys
    # Index:  0    1    2    3    4    5    6    7    8   9   10  11  12
    # Key:    #    S-   T-   K-   P-   W-   H-   R-   A   O   *   -E  -U
    # Index:  13   14   15   16   17   18   19   20   21  22
    # Key:    -F   -R   -P   -B   -L   -G   -T   -S   -D  -Z

    key_defs = [
        (0,  "#",   "flag"),
        (1,  "S",   "left"),
        (2,  "T",   "left"),
        (3,  "K",   "left"),
        (4,  "P",   "left"),
        (5,  "W",   "left"),
        (6,  "H",   "left"),
        (7,  "R",   "left"),
        (8,  "A",   "vowel"),
        (9,  "O",   "vowel"),
        (10, "*",   "flag"),
        (11, "E",   "vowel"),
        (12, "U",   "vowel"),
        (13, "F",   "right"),
        (14, "R",   "right"),
        (15, "P",   "right"),
        (16, "B",   "right"),
        (17, "L",   "right"),
        (18, "G",   "right"),
        (19, "T",   "right"),
        (20, "S",   "right"),
        (21, "D",   "right"),
        (22, "Z",   "right"),
    ]

    for idx, label, group in key_defs:
        if binary_input[idx] != "1":
            continue
        if group == "flag":
            if label == "#":
                result["number"] = True
            elif label == "*":
                result["star"] = True
        elif group == "left":
            result["left"] += label
        elif group == "vowel":
            result["vowels"] += label
        elif group == "right":
            result["right"] += label

    return result


def lookup_combo(combo: str, mapping: dict) -> str:
    """Look up a key combo in a mapping, trying longest match first."""
    if combo == "":
        return ""
    if combo in mapping:
        return mapping[combo]
    for length in range(len(combo), 0, -1):
        prefix = combo[:length]
        if prefix in mapping:
            return mapping[prefix] + lookup_combo(combo[length:], mapping)
    return combo.lower()


def apply_ortho_rules(word: str) -> str:
    """Apply orthographic rewrite rules to clean up phonetic output."""
    for pattern, replacement in ORTHO_RULES:
        word = word.replace(pattern, replacement)
    return word


def spell_correct(phonetic: str) -> str:
    """Three-layer spelling correction:
       1. Direct lookup in SPELLING_FIXES
       2. Fuzzy phonetic hash match against COMMON_WORDS
       3. Return ortho-cleaned phonetic as fallback
    """
    cleaned = apply_ortho_rules(phonetic)

    # Layer 1: exact phonetic override
    if cleaned in SPELLING_FIXES:
        return SPELLING_FIXES[cleaned]
    if phonetic in SPELLING_FIXES:
        return SPELLING_FIXES[phonetic]

    # Layer 1b: if it's already a known common word, return as-is
    common_set = set(COMMON_WORDS)
    if cleaned in common_set:
        return cleaned

    # Layer 2: fuzzy phonetic hash match
    h = _phonetic_hash(cleaned)
    if h in _FUZZY_TABLE:
        return _FUZZY_TABLE[h]

    # Also try hashing the raw phonetic
    h2 = _phonetic_hash(phonetic)
    if h2 in _FUZZY_TABLE:
        return _FUZZY_TABLE[h2]

    # Layer 3: return the ortho-cleaned version as best guess
    return cleaned


def translate(binary_input: str) -> str:
    """Translate a 23-bit binary steno chord into an English word."""
    keys = binary_to_keys(binary_input)

    # Number mode
    if keys["number"]:
        num_map = {"S": "1", "T": "2", "P": "3", "H": "4", "A": "5",
                   "O": "0", "F": "6", "R": "7", "L": "8", "T": "9"}
        digits = ""
        for k in keys["left"] + keys["vowels"] + keys["right"]:
            if k in num_map:
                digits += num_map[k]
        if digits:
            return digits

    onset = lookup_combo(keys["left"], LEFT_MAP)
    vowel = lookup_combo(keys["vowels"], VOWEL_MAP)
    coda = lookup_combo(keys["right"], RIGHT_MAP)

    phonetic = onset + vowel + coda
    corrected = spell_correct(phonetic)

    return corrected


def make_binary(*indices) -> str:
    """Helper: build a 23-bit string from key indices."""
    bits = ['0'] * 23
    for i in indices:
        bits[i] = '1'
    return ''.join(bits)


# ----------------------------------------------------------------
# QWERTY → STENO BINARY CONVERSION
# ----------------------------------------------------------------

# Maps each QWERTY key to a steno key index (0-22)
# Steno layout on a QWERTY keyboard:
#
#   1  2  3  4  5  6  7  8  9  0  -  =      ← all are # (index 0)
#   q  w  e  r  t  y  u  i  o  p  [  ]
#   S- T- P- H- *  * -F -P -L -T -D
#   a  s  d  f  g  h  j  k  l  ;  '
#   S- K- W- R- *  * -R -B -G -S -Z
#            c  v  n  m
#            A  O  E  U

QWERTY_TO_STENO = {
    # Number row → # (index 0)
    '1': 0, '2': 0, '3': 0, '4': 0, '5': 0,
    '6': 0, '7': 0, '8': 0, '9': 0, '0': 0,
    '-': 0, '=': 0,

    # Top letter row
    'q': 1,   # S-
    'w': 2,   # T-
    'e': 4,   # P-
    'r': 6,   # H-
    't': 10,  # *
    'y': 10,  # *
    'u': 13,  # -F
    'i': 15,  # -P
    'o': 17,  # -L
    'p': 19,  # -T
    '[': 21,  # -D
    ']': 22,  # (could be unused or -Z, see below)

    # Home row
    'a': 1,   # S-
    's': 3,   # K-
    'd': 5,   # W-
    'f': 7,   # R-
    'g': 10,  # *
    'h': 10,  # *
    'j': 14,  # -R
    'k': 16,  # -B
    'l': 18,  # -G
    ';': 20,  # -S
    "'": 22,  # -Z

    # Thumb row (bottom)
    'c': 8,   # A
    'v': 9,   # O
    'n': 11,  # E
    'm': 12,  # U
}

# Reverse lookup for display: index → QWERTY keys
STENO_INDEX_TO_NAME = {
    0: '#', 1: 'S-', 2: 'T-', 3: 'K-', 4: 'P-', 5: 'W-', 6: 'H-', 7: 'R-',
    8: 'A', 9: 'O', 10: '*', 11: '-E', 12: '-U',
    13: '-F', 14: '-R', 15: '-P', 16: '-B', 17: '-L', 18: '-G',
    19: '-T', 20: '-S', 21: '-D', 22: '-Z'
}


def qwerty_to_binary(qwerty_keys: str) -> str:
    """Convert a string of QWERTY key presses to a 23-bit steno binary string.

    The input is the set of QWERTY keys pressed simultaneously in a chord.
    E.g. typing 'sc' on QWERTY presses K- and A on the steno layout → binary for K+A.
    """
    bits = [0] * 23
    unknown = []

    for ch in qwerty_keys.lower():
        if ch == ' ':
            continue  # ignore spaces
        if ch in QWERTY_TO_STENO:
            bits[QWERTY_TO_STENO[ch]] = 1
        else:
            unknown.append(ch)

    if unknown:
        print(f"    Warning: unknown QWERTY keys ignored: {unknown}")

    return ''.join(str(b) for b in bits)


def format_keys_pressed(binary: str) -> str:
    """Show a visual representation of which steno keys are pressed."""
    pressed = []
    for i in range(23):
        if binary[i] == '1':
            pressed.append(STENO_INDEX_TO_NAME[i])
    return ' '.join(pressed)


def print_qwerty_layout():
    """Print the QWERTY-to-steno mapping as a reference."""
    print("  ┌─────────────────────────────────────────────────────┐")
    print("  │  QWERTY keyboard → Steno key mapping               │")
    print("  │                                                     │")
    print("  │  1  2  3  4  5  │  6  7  8  9  0  -  =             │")
    print("  │  #  #  #  #  #  │  #  #  #  #  #  #  #    (number) │")
    print("  │                 │                                   │")
    print("  │  q  w  e  r  t  │  y  u  i  o  p  [  ]             │")
    print("  │  S- T- P- H- *  │  * -F -P -L -T -D -Z   (top)    │")
    print("  │                 │                                   │")
    print("  │  a  s  d  f  g  │  h  j  k  l  ;  '                │")
    print("  │  S- K- W- R- *  │  * -R -B -G -S -Z      (home)   │")
    print("  │                 │                                   │")
    print("  │           c  v  │  n  m                             │")
    print("  │           A  O  │  E  U              (thumbs)       │")
    print("  └─────────────────────────────────────────────────────┘")


def main():
    print("=== Steno Engine (Rule-Based + Spelling Correction) ===\n")

    #  Index:  0  1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 17 18 19 20 21 22
    #  Key:    #  S  T  K  P  W  H  R  A  O  *  E  U  F  R  P  B  L  G  T  S  D  Z

    tests = [
        (make_binary(3, 8, 19),         "cat"),    # K + A + -T
        (make_binary(7, 8, 19),         "rat"),    # R + A + -T
        (make_binary(1, 8, 19),         "sat"),    # S + A + -T
        (make_binary(2, 3, 9, 19),      "dot"),    # TK(=d) + O + -T
        (make_binary(2, 3, 9, 18),      "dog"),    # TK(=d) + O + -G
        (make_binary(6, 8, 19),         "hat"),    # H + A + -T
        (make_binary(3, 8, 19, 20),     "cats"),   # K + A + -T + -S
        (make_binary(4, 9, 15),         "pop"),    # P + O + -P
        (make_binary(6, 8, 15),         "hap"),    # H + A + -P
        (make_binary(1, 8, 21),         "sad"),    # S + A + -D
        (make_binary(7, 9, 18),         "rog"),    # R + O + -G
        (make_binary(1, 9, 19),         "sot"),    # S + O + -T
        (make_binary(3, 8, 18),         "kag"),    # K + A + -G
        (make_binary(5, 9, 19),         "wot"),    # W + O + -T
        (make_binary(4, 8, 19),         "pat"),    # P + A + -T
        (make_binary(1, 2, 8, 14, 19),  "start"),  # S+T + A + -R+-T
    ]

    print("--- Binary Tests ---")
    for binary, expected in tests:
        result = translate(binary)
        status = "✓" if result == expected else "✗"
        keys = binary_to_keys(binary)
        print(f"  {status}  {binary} → \"{result}\"  (expected \"{expected}\")  keys={keys}")

    # Test QWERTY input
    print("\n--- QWERTY Input Tests ---")
    qwerty_tests = [
        ("scp",   "cat"),    # s=K-, c=A, p=-T  → KAT
        ("fcp",   "rat"),    # f=R-, c=A, p=-T  → RAT
        ("acp",   "sat"),    # a=S-, c=A, p=-T  → SAT
        ("wsvp",  "dot"),    # w=T-, s=K-, v=O, p=-T → TKOT (=d+o+t)
        ("wsvl",  "dog"),    # w=T-, s=K-, v=O, l=-G → TKOG (=d+o+g)
        ("rcp",   "hat"),    # r=H-, c=A, p=-T  → HAT
        ("acp;",  "cats"),   # a=S-, c=A, p=-T, ;=-S → KATS
        ("evc",   "pop"),    # e=P-, v=O, c=... wait — c=A! Not -P
    ]
    # Fix: "pop" = P-(e) + O(v) + -P(i)  →  "evi"
    qwerty_tests = [
        ("scp",   "cat"),    # s=K-, c=A, p=-T
        ("fcp",   "rat"),    # f=R-, c=A, p=-T
        ("acp",   "sat"),    # a=S-, c=A, p=-T  (a or q = S-)
        ("wsvp",  "dot"),    # w=T-, s=K-, v=O, p=-T
        ("wsvl",  "dog"),    # w=T-, s=K-, v=O, l=-G
        ("rcp",   "hat"),    # r=H-, c=A, p=-T
        ("acp;",  "cats"),   # a=S-, c=A, p=-T, ;=-S
        ("evi",   "pop"),    # e=P-, v=O, i=-P
        ("ac[",   "sad"),    # a=S-, c=A, [=-D
        ("qwcjp", "start"),  # q=S-, w=T-, c=A, j=-R, p=-T
    ]

    for qwerty, expected in qwerty_tests:
        binary = qwerty_to_binary(qwerty)
        result = translate(binary)
        keys_pressed = format_keys_pressed(binary)
        status = "✓" if result == expected else "✗"
        print(f"  {status}  qwerty \"{qwerty}\" → [{keys_pressed}] → \"{result}\"  (expected \"{expected}\")")

    # Interactive mode
    print("\n--- Interactive Mode ---")
    print_qwerty_layout()
    print()
    print("  Type your chord using QWERTY keys (pressed simultaneously).")
    print("  Example: type 'scp' for K+A+-T = 'cat'")
    print("  Prefix with '!' for raw steno notation (e.g. !KAT)")
    print("  Or enter 23 binary digits directly.")
    print("  Type 'q!' to quit (just 'q' is a steno key!)\n")

    while True:
        user_input = input("  > ").strip()
        if user_input == "q!":
            break
        if not user_input:
            continue

        try:
            # Detect input type
            if all(ch in '01' for ch in user_input) and len(user_input) == 23:
                # Binary input
                binary = user_input
            elif user_input.startswith('!'):
                # Raw steno notation (from previous steno_to_binary if you still have it)
                steno = user_input[1:]
                binary = steno_to_binary(steno)
            else:
                # QWERTY input (default)
                binary = qwerty_to_binary(user_input)

            keys = binary_to_keys(binary)
            phonetic_raw = (lookup_combo(keys["left"], LEFT_MAP)
                          + lookup_combo(keys["vowels"], VOWEL_MAP)
                          + lookup_combo(keys["right"], RIGHT_MAP))
            word = translate(binary)
            keys_pressed = format_keys_pressed(binary)
            print(f"    binary:   {binary}")
            print(f"    steno:    [{keys_pressed}]")
            print(f"    phonetic: \"{phonetic_raw}\"")
            print(f"    output:   \"{word}\"\n")

        except ValueError as e:
            print(f"    Error: {e}\n")


if __name__ == "__main__":
    main()
