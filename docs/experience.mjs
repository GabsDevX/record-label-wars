import { match, sequential } from './matching.mjs';
const $ = id => document.getElementById(id);
const copy = {
 en:{lab:'Technical Lab',support:'Support',headline:'Brazil meets America.',intro:'Explore two record catalogs, one pair of songs at a time.',br:'BRAZIL',us:'UNITED STATES',loading:'Loading the session…',selection:'THE SELECTION',playlist:'Open catalog playlist ↗',empty:'No pairs meet this minimum score. Try a lower setting.',previous:'← Previous',next:'Next →',artnote:'Original graphic sleeves, not album covers. Playlists open externally in their original order.',customize:'EXPLORE THE CATALOG',choose:'Choose the pairing style',original:'Original order',all:'Pair all tracks',selective:'Selective pairing',minimum:'Minimum compatibility',broad:'Broader selection',strict:'Stricter selection',notice:'Historical experiment: illustrative curatorial scores, not measured musical similarity. Recording identity and eligibility remain under review.',details:'Explore the calculations and documentary evidence ↗',repo:'Repository ↗',research:'Research ↗',footer:'Independent open-source experiment · No hosted audio or listener tracking.',round:'Pair',compatibility:'Illustrative score',sequentialNote:'Original lineup order.',optimalNote:'Maximum total score with all recordings paired.',thresholdNote:'Maximum total score among optional pairs meeting the minimum.',error:'Unable to load the session. See the repository for the original data.',rounds:'Select pair'},
 pt:{lab:'Laboratório técnico',support:'Apoiar',headline:'Brasil encontra os EUA.',intro:'Explore dois catálogos, um par de músicas de cada vez.',br:'BRASIL',us:'ESTADOS UNIDOS',loading:'Carregando a sessão…',selection:'A SELEÇÃO',playlist:'Abrir playlist do catálogo ↗',empty:'Nenhum par atende a este mínimo. Experimente um valor menor.',previous:'← Anterior',next:'Próximo →',artnote:'Capas gráficas próprias, não capas de álbuns. As playlists abrem externamente na ordem original.',customize:'EXPLORE O CATÁLOGO',choose:'Escolha o estilo de pareamento',original:'Ordem original',all:'Parear todas',selective:'Seleção por afinidade',minimum:'Compatibilidade mínima',broad:'Seleção mais ampla',strict:'Seleção mais restrita',notice:'Experimento histórico: pontuações curatoriais ilustrativas, não similaridade musical medida. A identidade e a elegibilidade das gravações estão em revisão.',details:'Explore os cálculos e as evidências documentais ↗',repo:'Repositório ↗',research:'Pesquisa ↗',footer:'Experimento independente e aberto · Sem áudio hospedado ou rastreamento de ouvintes.',round:'Par',compatibility:'Pontuação ilustrativa',sequentialNote:'Ordem original das seleções.',optimalNote:'Maior soma de pontuações com todas as gravações pareadas.',thresholdNote:'Maior soma de pontuações entre pares opcionais que atingem o mínimo.',error:'Não foi possível carregar a sessão. Consulte os dados originais no repositório.',rounds:'Selecionar par'}
};
let lang = navigator.language.toLowerCase().startsWith('pt') ? 'pt' : 'en';
let state = null, failed = false;
const tr = key => copy[lang][key];
const mode = () => document.querySelector('input[name=mode]:checked').value;
const initials = name => name.split(/\s+/).filter(Boolean).slice(0,2).map(w=>w[0].toUpperCase()).join('');
function localize(){
 document.documentElement.lang=lang==='pt'?'pt-BR':'en';
 document.querySelectorAll('[data-t]').forEach(e=>e.textContent=tr(e.dataset.t));
 for(const key of ['en','pt']) $(key).setAttribute('aria-pressed',String(key===lang));
 $('round-dots').setAttribute('aria-label',tr('rounds'));
 if(failed) $('status').textContent=tr('error');
 if(state) render();
}
function selectedAssignment(){
 const m=mode(), t=Number($('threshold').value);
 if(m==='sequential') return state.base;
 if(m==='optimal') return state.optimum;
 if(!state.cache.has(t)) state.cache.set(t,match(state.data.scores,t));
 return state.cache.get(t);
}
function render(){
 const {rows,columns,scores}=state.data, m=mode(), t=Number($('threshold').value);
 const pairs=selectedAssignment().pairs;
 $('slider-box').hidden=m!=='threshold';
 $('threshold-value').textContent=String(t);
 $('mode-note').textContent=tr(m==='sequential'?'sequentialNote':m==='optimal'?'optimalNote':'thresholdNote');
 state.index=Math.max(0,Math.min(state.index,pairs.length-1));
 $('round-title').textContent=tr('round')+' '+(pairs.length?state.index+1:0)+' / '+pairs.length;
 $('duo').hidden=!pairs.length;
 $('empty').hidden=!!pairs.length;
 $('prev').disabled=state.index===0;
 $('next').disabled=state.index>=pairs.length-1;
 $('round-dots').replaceChildren();
 if(!pairs.length){$('affinity').textContent='';return;}
 const [i,j]=pairs[state.index];
 for(const [prefix,item] of [['br',rows[i]],['us',columns[j]]]){
  $(prefix+'-artist').textContent=item.artist;
  $(prefix+'-track').textContent=item.track;
  $(prefix+'-initials').textContent=initials(item.artist);
 }
 $('affinity').textContent=tr('compatibility')+' · '+scores[i][j]+'/100';
 pairs.forEach((_,index)=>{
  const button=document.createElement('button');
  button.type='button';button.setAttribute('aria-label',tr('round')+' '+(index+1));
  button.setAttribute('aria-current',String(index===state.index));
  button.addEventListener('click',()=>{state.index=index;render();$('round-dots').children[index]?.focus();});
  $('round-dots').append(button);
 });
}
function reset(){state.index=0;render();}
$('en').addEventListener('click',()=>{lang='en';localize();});
$('pt').addEventListener('click',()=>{lang='pt';localize();});
localize();
fetch('data/matrix.json').then(r=>{if(!r.ok)throw Error(r.status);return r.json();}).then(data=>{
 state={data,base:sequential(data.scores),optimum:match(data.scores),cache:new Map(),index:0};
 document.querySelectorAll('input[name=mode]').forEach(e=>e.addEventListener('change',reset));
 $('threshold').addEventListener('input',reset);
 $('prev').addEventListener('click',()=>{state.index--;render();});
 $('next').addEventListener('click',()=>{state.index++;render();});
 render();$('status').hidden=true;$('session').hidden=false;
}).catch(()=>{failed=true;$('status').textContent=tr('error');});
