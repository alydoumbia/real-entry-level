// Reads a resume in the browser. Nothing here sends data anywhere.
const PDFJS = 'https://cdnjs.cloudflare.com/ajax/libs/pdf.js/3.11.174/';
const MAMMOTH = 'https://cdnjs.cloudflare.com/ajax/libs/mammoth/1.6.0/mammoth.browser.min.js';

const loadScript = src => new Promise((ok, bad) => {
  if (document.querySelector(`script[src="${src}"]`)) return ok();
  const s = Object.assign(document.createElement('script'), {src, onload: ok, onerror: () => { s.remove(); bad(new Error('Could not load the file reader. Paste your resume text instead.')); }});
  document.head.append(s);
});

export async function readFile(file) {
  if (file.size > 10e6) throw new Error('That file is over 10 MB. Try a smaller one, or paste the text.');
  const name = file.name.toLowerCase();
  if (name.endsWith('.pdf')) {
    await loadScript(PDFJS + 'pdf.min.js');
    await loadScript(PDFJS + 'pdf.worker.min.js'); // loaded as a plain script, so no cross-site worker is needed
    const pdf = await pdfjsLib.getDocument({data: await file.arrayBuffer(), isEvalSupported: false}).promise;
    const lines = [];
    for (let p = 1; p <= Math.min(pdf.numPages, 6); p++) {
      let y = null, line = '';
      for (const it of (await (await pdf.getPage(p)).getTextContent()).items) {
        if (y !== null && Math.abs(it.transform[5] - y) > 3) { lines.push(line); line = ''; }
        line += (line && !line.endsWith(' ') && it.str && !it.str.startsWith(' ') && it.hasEOL === false && it.width === 0 ? ' ' : '') + it.str;
        y = it.transform[5];
      }
      lines.push(line);
    }
    return lines.join('\n');
  }
  if (name.endsWith('.docx')) {
    await loadScript(MAMMOTH);
    return (await mammoth.extractRawText({arrayBuffer: await file.arrayBuffer()})).value;
  }
  if (/\.(txt|md)$/.test(name)) return file.text();
  throw new Error('Use a PDF, Word (.docx) or text file, or paste the text.');
}

// Same convention as pipeline/extract.py: patterns starting with "=" are case-sensitive.
const skillRegex = p => new RegExp(`(?:^|[^\\w+#.])(?:${p.replace(/^=/, '')})(?![\\w+#])`, p[0] === '=' ? 'm' : 'mi');
const escapeRe = s => s.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');

export function findRegion(text, vocab) {
  const cities = [...Object.entries(vocab.metros).flatMap(([m, cs]) => cs.map(c => [c, m])), ...Object.entries(vocab.cities)];
  for (const line of text.split('\n')) {
    for (const [c, r] of cities) if (new RegExp(`(^|[^\\w])${escapeRe(c)}(?!\\w)`, 'i').test(line)) return r;
    const m = line.match(/[A-Za-z.]+,\s*([A-Z]{2})\b/), state = m && vocab.states[m[1]];
    if (state) return state === 'California' ? 'California (other)' : state;
  }
  return '';
}

const MONTHS = 'jan feb mar apr may jun jul aug sep oct nov dec'.split(' ');
const DATE = '(?:(jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)[a-z]*\\.?,?\\s+|(\\d{1,2})/)?(20\\d\\d|19\\d\\d)';
const RANGE = new RegExp(`${DATE}\\s*(?:-|–|—|to)\\s*(?:${DATE}|(present|current|now|today))`, 'i');
const TECH = /engineer|developer|software|programm|\bintern\b|research|\bdata\b|machine learning|firmware|hardware|embedded|\bIT\b|technician|web|\bqa\b|\bux\b|designer/i;
const HEADINGS = [['work', /^(?:(?:work|professional|relevant|technical|industry|other)\s+)*(?:experience|employment|work history)\b/i],
  ['other', /^(education|projects?|(?:\w+\s+){0,2}projects|(?:\w+\s+)?skills|activities|leadership|awards|honors|certifications?|coursework|summary|objective|volunteer|publications|interests|languages)\b/i]];
const monthOf = (name, num, fallback) => name ? MONTHS.indexOf(name.slice(0, 3).toLowerCase()) : num ? num - 1 : fallback;

// Adds up tech jobs only, counting overlapping months once.
export function findExperience(text, now = new Date()) {
  const lines = text.split('\n').map(s => s.trim()).filter(Boolean), used = [], skipped = [], months = new Set();
  let section = '';
  lines.forEach((line, i) => {
    if (line.length < 45 && !/\d{4}/.test(line)) { const h = HEADINGS.find(([, rx]) => rx.test(line)); if (h) { section = h[0]; return; } }
    const m = section === 'work' && line.match(RANGE);
    if (!m) return;
    const start = +m[3] * 12 + monthOf(m[1], m[2], 0);
    const today = now.getFullYear() * 12 + now.getMonth();
    const end = Math.min(m[7] ? today : +m[6] * 12 + monthOf(m[4], m[5], m[3] === m[6] ? 11 : 0), today);
    const own = line.replace(RANGE, '').replace(/[|,·•\s-]+$/, '').trim();
    const near = [lines[i - 1], lines[i + 1]].filter(l => l && l.length < 90 && !/^[•\-*●▪]/.test(l) && !RANGE.test(l) && !HEADINGS.some(([, rx]) => rx.test(l)));
    const title = [own, ...near].find(l => TECH.test(l));
    if (title) { used.push(title); for (let k = start; k <= end; k++) months.add(k); }
    else skipped.push(own || near[0] || 'another job');
  });
  return {years: Math.round(months.size / 12 * 2) / 2, months: months.size, used, skipped};
}

export function parseResume(text, vocab) {
  const head = text.split('\n').slice(0, 12).join('\n');
  const skills = Object.entries(vocab.skills).filter(([, p]) => skillRegex(p).test(text)).map(([n]) => n);
  return {degree: /\bph\.?d\b/i.test(text) ? 'PhD' : /\bm\.?s\.?\b(?! office)|master[’']?s/i.test(text) ? "Master's" : '', region: findRegion(head, vocab) || findRegion(text, vocab), skills, ...findExperience(text)};
}

const CA = ['Southern California', 'Bay Area', 'California (other)'];

// Score out of 100: experience 40, region 30, skills 30.
export function scoreJob(job, me) {
  const need = job.years ?? 0, gap = need - me.years, why = [];
  const counted = job.projects && gap > 0 && gap <= 1; // the posting says internships or projects count
  const exp = gap <= 0 ? 40 : counted ? 35 : gap <= 1 ? 25 : gap <= 2 ? 8 : 0;
  why.push({ok: gap <= 0 || counted, text: job.years == null ? 'No years stated' : counted ? `Asks for ${job.years}+ years, projects or internships count` : `Asks for ${job.years}${job.years ? '+' : ''} years, you have ${me.years}`});
  const near = job.places.some(p => p.regions.includes(me.region)), remote = job.places.some(p => p.regions.includes('Remote (US)'));
  const state = CA.includes(me.region) && job.places.some(p => p.regions.some(r => CA.includes(r)));
  why.push({ok: near || remote, text: near ? `In ${me.region}` : remote ? 'Remote' : state ? 'Elsewhere in California' : 'Outside your region'});
  const have = job.skills.filter(s => me.skills.includes(s));
  if (job.skills.length) why.push({ok: have.length * 2 >= job.skills.length, text: `${have.length} of ${job.skills.length} skills`});
  const short = job.degree && me.degree !== 'PhD' && me.degree !== job.degree; // needs a higher degree
  if (short) why.push({ok: false, text: `Needs a ${job.degree}`});
  const skill = job.skills.length ? 30 * have.length / job.skills.length : 15;
  const total = Math.round(exp + (near ? 30 : remote ? 26 : state ? 12 : 0) + skill);
  return {score: short ? Math.min(total, 30) : total, why, have, inRegion: near, remote};
}
