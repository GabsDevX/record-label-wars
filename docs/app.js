import { match, sequential } from './matching.mjs';

const $ = id => document.getElementById(id);
const el = (tag, text, cls) => {
  const e = document.createElement(tag);
  if (text !== undefined) e.textContent = text;
  if (cls) e.className = cls;
  return e;
};
const fmt = n => n.toFixed(2);
const key = (i,j) => i + ':' + j;
const mode = () => document.querySelector('input[name=mode]:checked').value;

async function load(path) {
  const res = await fetch(path);
  if (!res.ok) throw new Error(path + ': HTTP ' + res.status);
  return res.json();
}

function verdict(item) { return el('span', item.verdict, 'verdict ' + item.verdict); }

function renderChecks(item) {
  const block = el('div');
  block.append(el('h3', item.artist), verdict(item));
  const ul = el('ul');
  for (const [field, check] of Object.entries(item.checks)) {
    const li = el('li', field.replaceAll('_',' ') + ': ' + check.status +
      (check.reviewed ? ' · reviewed' : ' · not reviewed') +
      (check.values.length ? ' · ' + check.values.join(' / ') : '') +
      (check.divergent_values ? ' · divergent values' : ''));
    for (const claim of check.evidence) {
      const p = el('p', claim.note || 'Source:');
      try {
        const url = new URL(claim.source);
        if (url.protocol === 'https:' || url.protocol === 'http:') {
          const a = el('a', url.hostname + ' ↗');
          a.href = url.href; a.target = '_blank'; a.rel = 'noopener noreferrer';
          p.append(' ', a);
        }
      } catch { p.append(' ', claim.source); }
      li.append(p);
    }
    ul.append(li);
  }
  block.append(ul);
  return block;
}

function start(data, evidence) {
  const { rows, columns, scores } = data;
  const base = sequential(scores), optimum = match(scores);
  const thresholds = new Map();
  let selected = [0,0], current, currentThreshold = null;
  const eligibility = [...evidence.rows, ...evidence.columns];
  const counts = Object.fromEntries(['ELIGIBLE','PENDING','INELIGIBLE'].map(v => [v, eligibility.filter(e => e.verdict === v).length]));
  $('status').textContent = 'Historical experiment loaded · ' + eligibility.length + ' candidates · scores are illustrative, not verified affinities.';
  $('version').textContent = data.matrix_version;
  $('matrix-size').textContent = rows.length + ' × ' + columns.length;
  $('elig-summary').textContent = counts.PENDING + ' pending / ' + counts.ELIGIBLE + ' eligible / ' + counts.INELIGIBLE + ' ineligible';
  $('baseline').textContent = base.total + ' pts / ' + base.pairs.length + ' pairs';
  $('optimum').textContent = optimum.total + ' pts / ' + optimum.pairs.length + ' pairs';
  const table = $('heatmap');
  const caption = el('caption', 'Historical compatibility scores by Brazilian and US artist', 'sr-only');
  const thead = el('thead'), head = el('tr');
  head.append(el('th','BR / US'));
  columns.forEach(c => { const th = el('th',c.artist); th.scope='col'; head.append(th); });
  thead.append(head);
  const tbody = el('tbody'), cells = [];
  rows.forEach((row,i) => {
    const tr = el('tr'), th = el('th',row.artist); th.scope='row'; tr.append(th);
    cells[i]=[];
    columns.forEach((col,j) => {
      const td=el('td'), btn=el('button',String(scores[i][j]));
      btn.type='button';
      btn.title=row.artist+' × '+col.artist+': '+scores[i][j];
      btn.setAttribute('aria-label',btn.title);
      const v=scores[i][j]/100;
      btn.style.backgroundColor='rgb('+Math.round(32-3*v)+','+Math.round(48+109*v)+','+Math.round(37+46*v)+')';
      btn.addEventListener('click',()=>{selected=[i,j];inspect();});
      td.append(btn); tr.append(td); cells[i][j]=btn;
    });
    tbody.append(tr);
  });
  table.replaceChildren(caption,thead,tbody);

  function inspect() {
    const [i,j]=selected;
    const chosen=current.pairs.some(([a,b])=>a===i&&b===j);
    const node=$('inspect');
    node.replaceChildren(el('h3',rows[i].artist+' × '+columns[j].artist),
      el('p',rows[i].track+' / '+columns[j].track),
      el('p','Stored compatibility: '+scores[i][j]+' / 100 · '+(chosen?'Selected in current assignment':'Not selected in current assignment')+
        (currentThreshold!==null && scores[i][j]<currentThreshold?' · Below threshold':'')),
      el('p','Reported method: Jaccard over manual descriptors (genre 37.5%, vocal profile 25%, identity and structure 37.5%). Raw descriptors are unavailable; no pair-specific rationale can be reconstructed.','muted small'));
    const checks=el('div',undefined,'checks');
    checks.append(renderChecks(evidence.rows[i]),renderChecks(evidence.columns[j]));
    node.append(checks);
  }

  function entry(item, ev) {
    const node=el('div');
    node.append(el('div',item.artist,'artist'),el('div',item.track,'track'),verdict(ev));
    return node;
  }
  function listInto(id, items, empty) {
    const node=$(id);node.replaceChildren();
    if (!items.length) {node.append(el('p',empty,'muted small'));return;}
    const ul=el('ul');items.forEach(t=>ul.append(el('li',t)));node.append(ul);
  }
  function render() {
    const m=mode(), threshold=Number($('threshold').value);
    $('threshold').disabled=m!=='threshold';
    $('threshold-value').textContent=String(threshold);
    currentThreshold=m==='threshold'?threshold:null;
    if(m==='threshold'&&!thresholds.has(threshold))thresholds.set(threshold,match(scores,threshold));
    current=m==='sequential'?base:m==='optimal'?optimum:thresholds.get(threshold);
    const n=current.pairs.length;
    $('total').textContent=String(current.total);
    $('pairs-count').textContent=n+' / '+Math.min(rows.length,columns.length);
    $('mean').textContent=n?fmt(current.total/n):'—';
    $('current').textContent=current.total+' pts / '+n+' pairs';
    $('mode-note').textContent=m==='sequential'?'Original index-by-index lineup order.':m==='optimal'?'Exact maximum-weight complete assignment; no score cutoff.':'Exact maximum-weight optional assignment; scores below '+threshold+' are excluded. Ties prefer more pairs.';
    const chosen=new Set(current.pairs.map(([i,j])=>key(i,j)));
    $('pairs').replaceChildren();
    if(!n)$('pairs').append(el('p','No pairs meet the current assignment constraints.','muted'));
    current.pairs.forEach(([i,j])=>{
      const p=el('div',undefined,'pair');
      const score=el('button',String(scores[i][j]),'score');
      score.type='button';score.style.cssText='border:0;background:none;cursor:pointer;padding:0';
      score.setAttribute('aria-label','Inspect '+rows[i].artist+' and '+columns[j].artist);
      score.addEventListener('click',()=>{selected=[i,j];inspect();$('inspect').scrollIntoView({block:'nearest'});});
      p.append(entry(rows[i],evidence.rows[i]),score,entry(columns[j],evidence.columns[j]));
      $('pairs').append(p);
    });
    listInto('change-list',optimum.pairs.filter(([i,j])=>!chosen.has(key(i,j))).map(([i,j])=>rows[i].artist+' × '+columns[j].artist+' ('+scores[i][j]+'): '+(currentThreshold!==null&&scores[i][j]<currentThreshold?'below threshold':'not selected in this assignment')),'All full-optimum pairs retained.');
    const usedRows=new Set(current.pairs.map(p=>p[0])),usedCols=new Set(current.pairs.map(p=>p[1]));
    listInto('unmatched-list',[...rows.filter((_,i)=>!usedRows.has(i)).map(x=>'BR · '+x.artist+' — '+x.track),...columns.filter((_,j)=>!usedCols.has(j)).map(x=>'US · '+x.artist+' — '+x.track)],'Every candidate is paired.');
    cells.forEach((row,i)=>row.forEach((btn,j)=>{
      btn.classList.toggle('chosen',chosen.has(key(i,j)));
      btn.classList.toggle('below',currentThreshold!==null&&scores[i][j]<currentThreshold);
      btn.setAttribute('aria-label',btn.title+(chosen.has(key(i,j))?', selected in assignment':'')+(currentThreshold!==null&&scores[i][j]<currentThreshold?', below threshold':''));
    }));
    inspect();
  }
  document.querySelectorAll('input[name=mode]').forEach(x=>x.addEventListener('change',render));
  $('threshold').addEventListener('input',render);
  render();
  $('lab').hidden=false;
}

Promise.all([load('data/matrix.json'),load('data/eligibility.json')]).then(([m,e])=>start(m,e)).catch(error=>{
  $('status').textContent='Unable to load this experiment: '+error.message+'. See the repository for the original data and Python engine.';
});
