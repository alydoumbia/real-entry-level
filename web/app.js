import {readFile, parseResume, scoreJob, findRegion} from './resume.js';

const $ = id => document.getElementById(id);
const esc = s => String(s).replace(/[&<>"']/g, c => `&#${c.charCodeAt(0)};`);
const SAMPLE = `Jordan Reyes
Irvine, CA | jordan@example.com
Education
B.S. Computer Engineering, 2023 - 2027
Experience
Software Engineering Intern, Example Labs
Jun 2026 - Sep 2026
Barista, Corner Cafe
Aug 2024 - May 2026
Projects
Pipelined processor in Verilog, tested on an FPGA with Vivado
Flight search app with Python, FastAPI, SQL and React
Skills
Python, C++, Java, SQL, Git, Linux, Verilog, machine learning, scikit-learn, Pandas`;

let data, vocab, me = null, view = {kind: 'grad', region: '', field: '', q: '', noReturn: false}, shown = 20;
const CA = ['Southern California', 'Bay Area', 'California (other)'];

function filtered() {
  const q = view.q.trim().toLowerCase();
  let jobs = data.jobs.filter(j => j.kind === view.kind && (!view.noReturn || j.school !== 'return') && (!view.field || j.field === view.field)
    && (!q || (j.title + ' ' + j.company).toLowerCase().includes(q)));
  if (me) jobs = jobs.map(j => ({...j, m: scoreJob(j, me)}));
  const r = view.region;
  if (r === 'mine') jobs = jobs.filter(j => j.m?.inRegion || j.m?.remote);
  else if (r === 'ca') jobs = jobs.filter(j => j.places.some(p => p.regions.some(x => CA.includes(x) || x === 'Remote (US)')));
  else if (r) jobs = jobs.filter(j => j.places.some(p => p.regions.includes(r)));
  if (me) jobs.sort((a, b) => b.m.score - a.m.score);
  return q ? jobs : mix(jobs);
}

// At most 3 jobs per company in each group of 10, so one big employer doesn't fill the list.
function mix(jobs) {
  const out = [], left = [...jobs];
  while (left.length) {
    const group = [], n = {};
    for (let i = 0; i < left.length && group.length < 10;) {
      const c = left[i].company;
      if ((n[c] || 0) < 3) { n[c] = (n[c] || 0) + 1; group.push(...left.splice(i, 1)); } else i++;
    }
    out.push(...group);
  }
  return out;
}

// Pick the city that fits the current filter, so the link opens the right posting.
function bestPlace(j) {
  const want = view.region === 'mine' || !view.region ? [me?.region, 'Remote (US)'] : view.region === 'ca' ? [...CA, 'Remote (US)'] : [view.region];
  for (const r of want) { const p = j.places.find(p => p.regions.includes(r)); if (p) return p; }
  return j.places[0];
}

const SCHOOL = {return: 'Must return to school after', enrolled: 'For current students', grads: 'Open to recent grads'};

function jobRow(j) {
  const intern = j.kind === 'intern', place = bestPlace(j);
  const cities = place.at.split(/\s*[;|]\s*/).filter(Boolean), want = CA.includes(view.region) || view.region && !['mine', 'ca'].includes(view.region) ? view.region : me?.region;
  const at = cities.find(c => want && findRegion(c, vocab) === want) || cities[0] || '', extra = cities.length + j.places.length - 2;
  const years = j.years == null ? '–' : j.years + (j.years ? '+' : '');
  const lead = me ? `${j.m.score}<small>match</small>` : intern ? `<span class="term">${esc(j.term || 'Intern')}</span>` : `${years}<small>${j.years == null ? 'none stated' : 'years asked'}</small>`;
  const why = me ? j.m.why.map(w => `<span class="${w.ok ? '' : 'no'}">${esc(w.text)}</span>`) : j.projects ? ['<span>Projects or internships count</span>'] : [];
  if (me && intern && j.term) why.unshift(`<span>${esc(j.term)}</span>`);
  if (SCHOOL[j.school]) why.push(`<span class="${j.school === 'return' ? 'no' : ''}">${SCHOOL[j.school]}</span>`);
  if (!me && j.degree) why.push(`<span class="no">Needs a ${esc(j.degree)}</span>`);
  const skills = j.skills.map(s => me && j.m.have.includes(s) ? `<b>${esc(s)}</b>` : esc(s)).join(', ');
  const link = /^https:\/\//.test(place.url) ? `<a class="go" href="${esc(place.url)}" target="_blank" rel="noopener">View job</a>` : '<span class="note">Sample posting</span>';
  return `<li><div class="big">${lead}</div><div><h3>${esc(j.title)}</h3><p>${esc(j.company)}, ${esc(at)}${extra > 0 ? ` and ${extra} more place${extra > 1 ? 's' : ''}` : ''}</p>
    ${why.length ? `<div class="why">${why.join('')}</div>` : ''}${j.kind === 'stretch' && j.quote ? `<blockquote>“${esc(j.quote)}”</blockquote>` : ''}${skills ? `<p class="sk">${skills}</p>` : ''}</div>
    <div class="act">${link}<p class="note">${j.posted ? 'Posted ' + new Date(j.posted + 'T12:00').toLocaleDateString('en-US', {month: 'short', day: 'numeric', ...(j.posted.slice(0, 4) === data.updated.slice(0, 4) ? {} : {year: 'numeric'})}) : ''}</p></div></li>`;
}

function drawJobs() {
  const jobs = filtered();
  $('jt').textContent = me ? 'Your matches' : 'Jobs';
  $('count').textContent = jobs.length ? `${jobs.length} ${view.kind === 'intern' ? 'internship' : 'job'}${jobs.length > 1 ? 's' : ''}, ${me ? 'best match' : 'newest'} first${view.q ? '' : ', mixed by company'}` : 'Nothing fits these filters. Try another region or field.';
  $('list').innerHTML = jobs.slice(0, shown).map(jobRow).join('');
  $('more').hidden = jobs.length <= shown;
  document.querySelectorAll('[data-v]').forEach(b => b.setAttribute('aria-pressed', b.dataset.v === view.kind));
  $('returnbox').hidden = view.kind !== 'intern';
}

function drawRegions() {
  const all = [...new Set(data.jobs.flatMap(j => j.places.flatMap(p => p.regions)))].sort();
  $('region').innerHTML = (me?.region ? '<option value="mine">My region and remote</option>' : '') + '<option value="">Anywhere in the US</option><option value="ca">California and remote</option>'
    + all.map(r => `<option>${esc(r)}</option>`).join('');
  $('region').value = view.region;
  const mine = [...new Set([...Object.keys(vocab.metros), 'California (other)', ...Object.values(vocab.states).filter(s => s !== 'California')])].sort();
  $('myregion').innerHTML = '<option value="">Choose your region</option>' + mine.map(r => `<option>${esc(r)}</option>`).join('');
}

function drawMe() {
  $('me').hidden = !me;
  drawRegions();
  if (me) {
    $('myregion').value = me.region;
    $('myyears').value = me.years;
    const jobs = me.used.length ? `Counted ${me.months} month${me.months === 1 ? '' : 's'} of tech work: ${me.used.join('; ')}.` : 'No dated tech jobs found, so experience starts at 0.';
    $('how').textContent = jobs + (me.skipped.length ? ` Left out: ${me.skipped.join('; ')}.` : '') + ' Fix anything that looks wrong and your matches update.';
    $('myskills').innerHTML = me.skills.map(s => `<button class="chip" data-s="${esc(s)}" aria-label="Remove ${esc(s)}">${esc(s)}<span>×</span></button>`).join('') || '<p class="note">No known skills found. Add some above.</p>';
  }
  drawJobs();
}

function useText(text) {
  if (text.trim().length < 60) return void ($('msg').textContent = 'There is not enough text in that resume. If it is a scanned PDF, paste the text instead.');
  me = parseResume(text, vocab);
  view = {...view, region: me.region ? 'mine' : '', field: '', q: ''};
  $('q').value = $('field').value = $('text').value = '';
  shown = 20;
  $('paste').hidden = true;
  $('msg').textContent = '';
  drawMe();
  $('me').scrollIntoView({behavior: matchMedia('(prefers-reduced-motion:reduce)').matches ? 'auto' : 'smooth'});
}

async function useFile(file) {
  if (!file) return;
  $('msg').textContent = 'Reading your resume';
  try { useText(await readFile(file)); } catch (e) { $('msg').textContent = /^(Use a|That file|Could not load)/.test(e.message) ? e.message : 'That file could not be read. Paste the text instead.'; }
  $('file').value = '';
}

function drawRank() {
  $('key').textContent = `${data.companies.filter(c => !c.grad).length} of ${data.companies.length}`;
  $('board').innerHTML = data.companies.slice(0, 30).map(c =>
    `<button data-c="${esc(c.name)}" aria-label="${esc(c.name)}: ${c.grad} of ${c.tech} tech jobs, ${c.interns} internships"><span>${esc(c.name)}</span><i style="--w:${100 * c.grad / c.tech}%"></i><span>${c.grad} of ${c.tech}</span><span>${c.interns}</span></button>`
  ).join('') || '<p>No company has enough tech jobs to rank yet.</p>';
  $('foot').textContent = `Updated ${new Date(data.updated + 'T12:00').toLocaleDateString('en-US', {dateStyle: 'long'})}. ${data.sample ? 'All companies and postings here are invented.' : 'Postings come from public Greenhouse, Lever and Ashby job feeds.'}`;
}

function bind() {
  $('pick').onclick = () => $('file').click();
  $('file').onchange = e => useFile(e.target.files[0]);
  $('openpaste').onclick = () => { $('paste').hidden = !$('paste').hidden; if (!$('paste').hidden) $('text').focus(); };
  $('usepaste').onclick = () => useText($('text').value);
  $('demo').onclick = () => useText(SAMPLE);
  $('clear').onclick = () => { me = null; if (view.region === 'mine') view.region = ''; drawMe(); $('top').scrollIntoView(); };
  addEventListener('dragover', e => { e.preventDefault(); $('drop').classList.add('over'); });
  addEventListener('dragleave', e => { if (!e.relatedTarget) $('drop').classList.remove('over'); });
  addEventListener('drop', e => { e.preventDefault(); $('drop').classList.remove('over'); useFile(e.dataTransfer.files[0]); });
  $('myregion').onchange = e => { me.region = e.target.value; view.region = me.region ? 'mine' : ''; drawMe(); };
  $('myyears').oninput = e => { me.years = Math.max(0, +e.target.value || 0); drawJobs(); };
  $('skilllist').innerHTML = Object.keys(vocab.skills).map(s => `<option value="${esc(s)}">`).join('');
  $('addskill').onchange = e => {
    const s = Object.keys(vocab.skills).find(k => k.toLowerCase() === e.target.value.trim().toLowerCase());
    if (s && !me.skills.includes(s)) me.skills.push(s);
    e.target.value = '';
    drawMe();
  };
  $('myskills').onclick = e => { const b = e.target.closest('[data-s]'); if (b) { me.skills = me.skills.filter(s => s !== b.dataset.s); drawMe(); } };
  for (const id of ['q', 'region', 'field']) $(id).oninput = e => { view[id] = e.target.value; shown = 20; drawJobs(); };
  document.querySelectorAll('[data-v]').forEach(b => b.onclick = () => { view.kind = b.dataset.v; shown = 20; drawJobs(); });
  $('noreturn').onchange = e => { view.noReturn = e.target.checked; shown = 20; drawJobs(); };
  $('more').onclick = () => { shown += 20; drawJobs(); };
  $('board').onclick = e => {
    const b = e.target.closest('[data-c]');
    if (!b) return;
    const c = data.companies.find(x => x.name === b.dataset.c);
    view = {...view, kind: c.grad || !c.interns ? 'grad' : 'intern', region: '', field: '', q: c.name};
    $('q').value = c.name; $('region').value = $('field').value = '';
    drawJobs();
    $('jobs').scrollIntoView();
  };
}

async function start(saved) {
  try {
    [data, vocab] = await Promise.all(['jobs.json', 'vocab.json'].map(async f => { const r = await fetch(f); if (!r.ok) throw r; return r.json(); }));
  } catch { $('count').textContent = 'The job list could not load. Refresh to try again.'; return; }
  $('sample').hidden = !data.sample;
  if (saved?.view?.kind) { me = saved.me; view = saved.view; $('noreturn').checked = view.noReturn; $('q').value = view.q; $('field').value = view.field; }
  bind();
  drawRank();
  drawMe();
}

// Only used in the claude.ai preview: keeps your place when the page updates.
const hot = window.claude?.hot;
hot?.snapshot?.(() => ({me, view}));
hot?.ready ? hot.ready(start) : start(hot?.data);
