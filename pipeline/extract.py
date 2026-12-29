"""Turn one raw job posting into facts: years asked for, region, field, skills, verdict."""
import html
import json
import re
from pathlib import Path

VOCAB = json.loads((Path(__file__).parent.parent / "web" / "vocab.json").read_text())
WORDS = {w: i for i, w in enumerate("zero one two three four five six seven eight nine ten".split())}

NUM = r"(\d{1,2}|" + "|".join(WORDS) + r")(?:\s*\(\w+\))?"
YEARS = re.compile(rf"\b{NUM}\s*(?:\+|plus\b|or more\b)?(?:\s*(?:-|–|—|to)\s*{NUM})?\s*\+?\s*(?:years?|yrs?)\b", re.I)
CONTEXT = re.compile(r"experience|background|working|worked|building|developing|professional|industry|hands-on|expertise|(years?|yrs?) (in|of|with|\w+ing)\b", re.I)
NOT_A_REQUIREMENT = re.compile(
    r"(past|last|next) \w+ years|for (over|more than|nearly) \w+ years|years (old|ago|of age)|founded|anniversary|vesting"
    r"|[- ]years? (degree|program|contract)|our (team|founders|leaders)\b", re.I)
UPPER_BOUND = re.compile(r"(less than|fewer than|up to|no more than|under|maximum of)\s*$", re.I)
PREFERRED = re.compile(r"prefer|nice[- ]to[- ]have|bonus|ideally|a plus|desired|not required", re.I)
REQUIRED = re.compile(r"require|must have|minimum|basic qual|what you.ll need|what we.re looking for|you have|who you are|qualifications", re.I)
BACHELOR = re.compile(r"\bb\.?s\.?c?\b|bachelor|undergrad", re.I)
ADVANCED = re.compile(r"\bm\.?s\.?c?\b|master|ph\.?d|doctorate", re.I)

ENTRY = re.compile(
    r"new[- ]?grad|entry[- ]level|\bjunior\b|\bjr\b|early[- ]career|early in career|\buniversity\b|\bgraduate\b|recent grad"
    r"|\bassociate\b(?! (director|manager|principal|general|vp))|\blevel 1\b|\b(engineer|developer|scientist|analyst) (I|1)\b(?!-)", re.I)
SENIOR = re.compile(r"\b(senior|sr|staff|principal|lead|manager|director|head|vp|chief|architect|distinguished|fellow|II|III|IV|V)\b|\b(engineer|developer|scientist|analyst) [2-9]\b", re.I)
INTERN = re.compile(r"\bintern(ship)?s?\b|\bco-?op\b", re.I)
SEASON = r"summer|fall|autumn|winter|spring"
TERM = re.compile(rf"\b({SEASON})\s*(?:of\s*)?'?(20\d\d)\b|\b(20\d\d)\s+({SEASON})\b", re.I)
GRAD_DATE = re.compile(rf"\b(jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec|{SEASON})[a-z]*\.?(?:/\w+)?,?\s+(20\d\d)", re.I)
RETURN = re.compile(r"return(ing)? to (school|campus|college|university|(your|the|their) (studies|degree|program|university)|an? (\w+ ){0,3}(program|degree|school|university))"
                    r"|(semester|quarter|term)s? (left|remaining)|remaining (semester|quarter|term)|at least (one|1|two|2) (more |additional )?(semester|quarter|term)", re.I)
ENROLLED = re.compile(r"(currently|actively|must be) (enrolled|pursuing|working towards?)|enrolled (in|at)|current enrollment|\bpursuing an? "
                      r"|(undergraduate|university|college|graduate|phd) students?\b|rising (junior|senior)|pursuit of a", re.I)
RECENT_GRAD = re.compile(r"recent(ly)? (\w+ )?grad(uate|uated|uates|s)?\b|(pursuing or|have) received a degree", re.I)
MONTHS = "jan feb mar apr may jun jul aug sep oct nov dec".split()
PROJECTS_COUNT = re.compile(r"intern(ship)?s?\b|co-?ops?\b|academic project|club|project work|extracurricular", re.I)
SKIP = re.compile(r"high school|\btutor\b|apprentice|\bwelder|\bbuyer\b|sourcing|technician|\boperator\b|facilities|supply chain|supplier|scheduler|\bcivil\b|(project|program|product) manage|construction|specialist|planner|coordinator|inspector|machinist|\bsales\b|recruit|account|solutions|marketing|counsel|customer|support", re.I)
FIELDS = [
    ("Hardware", re.compile(r"hardware|embedded|firmware|fpga|asic|\brtl\b|silicon|electrical|\bpcb\b|\bsoc\b|design verification|analog|\bcpu\b", re.I)),
    ("ML and data", re.compile(r"machine learning|\bml\b|\bai\b|data (scien|engineer|analyst|analytics)|research (engineer|scien)|applied scien|deep learning|computer vision", re.I)),
    ("Software", re.compile(r"software|developer|front[- ]?end|back[- ]?end|full[- ]?stack|\bweb\b|mobile (engineer|developer|software)|\bios\b|android|site reliability|devops|infrastructure|platform engineer|security engineer", re.I)),
]
FOREIGN = re.compile(
    r"canada|toronto|vancouver|ontario|montreal|london|\buk\b|united kingdom|ireland|dublin|india|bangalore|bengaluru|hyderabad|germany|berlin|munich|france|paris"
    r"|poland|warsaw|spain|madrid|barcelona|netherlands|amsterdam|israel|tel aviv|singapore|japan|tokyo|korea|seoul|china|shanghai|taiwan|australia|sydney"
    r"|brazil|mexico|emea|apac|europe|sweden|stockholm|switzerland|zurich|romania|portugal|lisbon|costa rica|argentina|colombia|philippines", re.I)
CITY = {c: m for m, cs in VOCAB["metros"].items() for c in cs} | VOCAB["cities"]
CITY_RE = [(re.compile(rf"\b{re.escape(c)}(?!\w)", re.I), r) for c, r in CITY.items()]


def skill_regex(pattern):
    """Patterns starting with '=' are case-sensitive (C, Go, Swift)."""
    exact = pattern.startswith("=")
    return re.compile(rf"(?:^|[^\w+#.])(?:{pattern.removeprefix('=')})(?![\w+#])", re.M | (0 if exact else re.I))


SKILLS = {name: skill_regex(p) for name, p in VOCAB["skills"].items()}


BLOCK = re.compile(r"br|/?(p|li|ul|ol|div|h\d)", re.I)


def to_lines(raw):
    text = html.unescape(html.unescape(raw or ""))
    text = re.sub(r"<(/?\w+)(?:\"[^\"]*\"|'[^']*'|[^'\">])*>", lambda m: "\n" if BLOCK.fullmatch(m[1]) else "", text)
    text = re.sub(r"<[^>]+>", "", text).replace("\xa0", " ").replace("’", "'")
    return [s for s in (re.sub(r"\s+", " ", l).strip(" •*-") for l in text.split("\n")) if s]


def number(s):
    return WORDS[s.lower()] if s.lower() in WORDS else int(s)


def is_optional(sentence):
    """'5+ years preferred' is optional. '5+ years, ideally at a startup' is not: only the startup part is."""
    m = YEARS.search(sentence)
    head = re.split(r"[,;(–—]| - |\bideally\b|\bpreferably\b", sentence[m.end():])[0] if m else ""
    return bool(PREFERRED.search(sentence[:m.end()] + head)) if m else bool(PREFERRED.search(sentence))


def lowest_years(sentence):
    """Fewest years a bachelor's graduate could have and still meet this sentence."""
    first = re.split(r";\s*or\s", sentence, flags=re.I)[0]
    if first == sentence and "in lieu of" in sentence.lower():
        first = sentence[:YEARS.search(sentence).start()] if YEARS.search(sentence) else sentence
    if first != sentence and BACHELOR.search(first) and not YEARS.search(first):
        return 0  # "Bachelor's degree; or 2+ years in lieu of a degree"
    clauses = re.split(r",? or (?=an? |ph|m\.?s|b\.?s|master|bachelor|\d)", sentence, flags=re.I)
    if any(BACHELOR.search(c) for c in clauses):
        clauses = [c for c in clauses if BACHELOR.search(c) or not ADVANCED.search(c)]
    found = []
    for clause in clauses:
        asks = []
        for m in YEARS.finditer(clause):
            n = 0 if UPPER_BOUND.search(clause[:m.start()]) else number(m[1])
            if n <= 15:
                asks.append(n)
        if asks:
            found.append(max(asks))
    if not found and (m := YEARS.search(sentence)) and number(m[1]) <= 15:
        return number(m[1])  # "Bachelor's or Master's degree and 3+ years"
    return min(found) if found else None


def years_asked(lines):
    """Return (required years or None, preferred years or None, the line that says so)."""
    required, preferred, quote, pref_section = None, None, "", False
    for line in lines:
        if len(line) < 70 and not YEARS.search(line):
            if PREFERRED.search(line):
                pref_section = True
            elif REQUIRED.search(line) or line.endswith(":"):
                pref_section = False
        for s in re.split(r"(?<=[.!?])\s+(?=[A-Z])", line):
            if not CONTEXT.search(s) or NOT_A_REQUIREMENT.search(s):
                continue
            n = lowest_years(s)
            if n is None:
                continue
            if pref_section or is_optional(s):
                preferred = max(n, preferred or 0)
            elif required is None or n > required:
                required, quote = n, s
    return required, preferred, quote[:220]


def regions(location):
    """'Irvine, CA; Remote' -> ['Southern California', 'Remote (US)']"""
    out = []
    for part in re.split(r"[;|/•]| or | and ", location or ""):
        if FOREIGN.search(part):
            continue
        hits = [r for rx, r in CITY_RE if rx.search(part)]
        if not hits:
            m = re.search(r"(?:^|[,\-\s(])([A-Z]{2})\b", part)
            name = VOCAB["states"].get(m[1]) if m else None
            name = name or next((n for n in sorted(VOCAB["states"].values(), key=len, reverse=True) if n.lower() in part.lower()), None)
            hits = [("California (other)" if name == "California" else name)] if name else []
        if re.search(r"remote", part, re.I):
            out.append("Remote (US)")
        out += hits
    return list(dict.fromkeys(out))


def field_of(title):
    return next((name for name, rx in FIELDS if rx.search(title)), None)


def intern_facts(title, lines, posted):
    """Season, and what the posting says about being a student: return, grads, enrolled or ''."""
    about_term = [re.sub(r"\([^)]*grad[^)]*\)", "", title, flags=re.I)] + [l for l in lines if "graduat" not in l.lower()]
    m = next((m for m in map(TERM.search, about_term) if m), None)
    season, year = ((m[1] or m[4]).title(), int(m[2] or m[3])) if m else ("", 0)
    # Month the internship ends. With no season given, assume the summer after the posting date.
    if season:
        ends = year * 12 + {"Winter": 4, "Spring": 6, "Summer": 9}.get(season, 12)
    else:
        ends = (int(posted[:4] or 0) + (posted[5:7] >= "07")) * 12 + 9 if posted else 0
    school = ""
    for line in lines:
        if RETURN.search(line):
            school = "return"
            break
        if ends and re.search(r"graduat", line, re.I):
            dates = [int(d[2]) * 12 + (MONTHS.index(d[1][:3].lower()) + 1 if d[1][:3].lower() in MONTHS else {"win": 12, "spr": 5, "sum": 8}.get(d[1][:3].lower(), 12))
                     for d in GRAD_DATE.finditer(line)]
            if dates and min(dates) > ends and not re.search(r"\b(by|before|no later than)\b", line, re.I):
                school = "return"  # graduates after the internship ends, so still a student then
                break
        if RECENT_GRAD.search(line) and "please apply" not in line:
            school = "grads"
        elif ENROLLED.search(line) and not school:
            school = "enrolled"
    return {"term": f"{season} {year}" if m else "", "school": school}


def degree_needed(title, lines, quote, intern):
    """'PhD' or "Master's" when a bachelor's degree is not enough, else ''."""
    asks = [title, quote] + ([l for l in lines if ENROLLED.search(l)] if intern else [])
    for s in asks:
        if ADVANCED.search(s) and not BACHELOR.search(s) and not re.search(r"no (master|ph)|prefer|a plus|equivalent", s, re.I):
            return "Master's" if re.search(r"\bm\.?s\.?c?\b|master", s, re.I) else "PhD"
    return ""


BOILERPLATE = re.compile(r"salary|compensation|benefits|401\(?k|equal opportunity|accommodation|veteran|insurance|paid time off|equity", re.I)


def model_text(title, lines):
    """What the model reads: the title and the short, job-specific lines."""
    return "\n".join([title] + [l for l in lines if len(l) <= 300 and not BOILERPLATE.search(l)])


def in_scope(job):
    """A US tech posting, at any level."""
    return bool(field_of(job["title"]) and regions(job["location"]) and not SKIP.search(job["title"]))


def process(job, model=None, labels=None):
    """Return the public record for a posting, or None if it is not for new grads or interns."""
    title = job["title"].strip()
    if not in_scope(job) or SENIOR.search(title):
        return None
    intern, claims = bool(INTERN.search(title)), bool(ENTRY.search(title))
    lines = to_lines(job["description"])
    text = title + "\n" + "\n".join(lines)
    required, preferred, quote = years_asked(lines)
    if not intern:
        if required is None and not claims:
            # Nothing states a level. Use its label if it has one, else keep it only if the model is confident.
            label = (labels or {}).get(job["id"])
            if label == "0" or (label is None and (model is None or model.predict_proba([model_text(title, lines)])[0][1] < 0.8)):
                return None
        if (required or 0) > 2:
            return None
    return {
        "id": job["id"], "company": job["company"], "title": title, "field": field_of(title),
        "kind": "intern" if intern else "stretch" if required == 2 else "grad",
        "places": [{"at": job["location"], "regions": regions(job["location"]), "url": job["url"]}],
        "years": required, "prefers": preferred, "quote": quote, "claims": claims,
        "projects": bool(required and PROJECTS_COUNT.search(quote)), "degree": degree_needed(title, lines, quote, intern),
        "skills": [n for n, rx in SKILLS.items() if rx.search(text)], "posted": job["posted"],
        **(intern_facts(title, lines, job["posted"]) if intern else {}),
    }


def merge(jobs):
    """Combine copies of one job that are posted once per city."""
    out = {}
    for j in jobs:
        same = out.setdefault((j["company"], j["title"], j["kind"], j["years"], j["degree"]), j)
        if same is not j:
            same["places"] += [p for p in j["places"] if p["at"] not in {q["at"] for q in same["places"]}]
            same["posted"] = max(same["posted"], j["posted"])
    return list(out.values())
