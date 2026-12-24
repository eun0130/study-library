// AI 하루 수업 자료 검사와 목록 갱신.
// node lesson.mjs check <lesson.json> <index.json>   오류를 모두 출력, 있으면 종료 코드 1
// node lesson.mjs pack  <lesson.json> <index.json>   index.json 을 갱신
// 화면(index.html)도 svgErr 를 여기서 가져다 쓴다. 그래서 node 모듈은 맨 아래에서만 부른다
export const FIELDS=['주식','세금','부동산','반도체','연금','퇴직 후','노후','재테크'];
const H=36e5,KEEP=14;
const str=x=>typeof x==='string'&&x.trim()!=='';
const arr=x=>Array.isArray(x)?x:[];
const obj=x=>x&&typeof x==='object'&&!Array.isArray(x)?x:{};

// 블록마다 꼭 있어야 하는 글 칸
const BLOCK={p:['x'],h:['x'],box:['x'],list:['items'],pic:['svg','vb','alt'],bars:['rows'],columns:['rows','alt'],timeline:['points','alt'],reveal:['q','x'],copy:['x'],input:['id','label'],dial:['label','levels'],slider:['label','min','max','step','value','bands'],check:['q','o','why','again'],say:['x'],help:['items'],terms:['items'],bet:['x'],src:['x','url']};

export function calc(s){
  const k=String(s).match(/\d+(?:\.\d+)?|[-+*/()]|\S/g)||[];let i=0;
  const atom=()=>{const t=k[i++];if(t==='-')return -atom();if(t==='('){const v=sum();if(k[i++]!==')')throw Error('괄호');return v}if(/^\d/.test(t||''))return +t;throw Error('산수가 아님: '+s)};
  const mul=()=>{let v=atom();while(k[i]==='*'||k[i]==='/'){const o=k[i++],r=atom();v=o==='*'?v*r:v/r}return v};
  const sum=()=>{let v=mul();while(k[i]==='+'||k[i]==='-'){const o=k[i++],r=mul();v=o==='+'?v+r:v-r}return v};
  const v=sum();if(i<k.length||!Number.isFinite(v))throw Error('산수가 아님: '+s);return v}

const TAGS=new Set('g rect circle ellipse path line polyline polygon text tspan use'.split(' '));
const ATTR=/^(id|x|y|x1|y1|x2|y2|dx|dy|cx|cy|r|rx|ry|d|points|width|height|fill|fill-opacity|fill-rule|stroke|stroke-width|stroke-opacity|stroke-dasharray|stroke-linecap|stroke-linejoin|opacity|transform|text-anchor|font-size|font-weight|href|class)$/;
export function svgErr(s){
  const st=[],re=/<(\/?)([a-zA-Z]+)((?:\s+[\w:-]+="[^"<>]*")*)\s*(\/?)>/g;let m,last=0;
  while(m=re.exec(s)){
    if(/[<>]/.test(s.slice(last,m.index)))return '읽을 수 없는 태그';last=re.lastIndex;
    if(!TAGS.has(m[2]))return `허용 안 된 요소 ${m[2]}`;
    if(m[1]){if(st.pop()!==m[2])return `${m[2]} 짝이 안 맞음`;continue}
    for(const a of m[3].matchAll(/([\w:-]+)="([^"]*)"/g)){if(/[&\\]/.test(a[2]))return '속성에 & 나 \\ 를 쓸 수 없음';if(!ATTR.test(a[1]))return `허용 안 된 속성 ${a[1]}`;if(a[1]==='href'&&!/^#(octo|dive|fish|clam|chest)$/.test(a[2]))return `href ${a[2]}`;if(a[1]==='class'&&a[2]!=='jua')return 'class 는 jua 만';if(a[1]==='id'&&a[2]!=='mover')return 'id 는 mover 만';if(/url\((?!#(sea|sky)\))/i.test(a[2]))return `url ${a[2]}`}
    if(!m[4])st.push(m[2])}
  if(/[<>]/.test(s.slice(last)))return '읽을 수 없는 태그';
  return st.length?`${st.pop()} 를 닫지 않음`:''}

const norm=u=>{try{const x=new URL(u);[...x.searchParams.keys()].forEach(k=>/^(utm_|fbclid|gclid|ref$|from$|sid$)/.test(k)&&x.searchParams.delete(k));return x.host.replace(/^(www|m|mobile)\./,'')+x.pathname.replace(/\/$/,'').replace(/^\/mnews(?=\/article\/)/,'')+x.search}catch{return ''}};
const grams=t=>{const s=String(t).replace(/[^\p{L}\p{N}]/gu,'');return new Set(Array.from({length:Math.max(s.length-1,0)},(_,i)=>s.slice(i,i+2)))};
const alike=(a,b)=>{const x=grams(a),y=grams(b);if(!x.size||!y.size)return 0;let n=0;x.forEach(g=>y.has(g)&&n++);return 2*n/(x.size+y.size)};

// 화면에 보이는 글자 수(그림, 주소 제외)
const len=o=>{let n=0;(function w(x,k){if(typeof x==='string'){if(!['svg','url','t','vb','alt','at'].includes(k))n+=x.length}else if(x&&typeof x==='object')Object.entries(x).forEach(([k,v])=>w(v,k))})(o,'');return n};
const TODAY=/오늘부터|오늘 (?:발표|공개|나왔)|방금 (?:발표|공개|나온|나왔|선보)|어제 [^."]{0,20}(?:선보|발표|공개|내놓|출시)/;

export function check(L,ix){
  const E=[],bad=(w,m)=>E.push(`${w}: ${m}`);L=obj(L);
  const need=(o,ks,w)=>ks.forEach(k=>str(obj(o)[k])||bad(w,`${k} 글이 비었음`));
  const quizlike=(c,w)=>{const o=arr(c.o);if(o.length<2||!o.every(str))bad(w,'보기 o 는 글 2개 이상');if(!Number.isInteger(c.a)||c.a<0||c.a>=o.length)bad(w,'정답 번호 a 가 범위 밖')};
  const texts=x=>Array.isArray(x)&&x.length>0&&x.every(str),pairs=(x,n)=>Array.isArray(x)&&x.length>0&&x.every(r=>Array.isArray(r)&&r.slice(0,n).every(str)&&r.length>=n);
  // top: 개념·따라 하기 장 바로 아래. 답을 기록하는 블록은 여기에만 둘 수 있다
  const block=(b,w,top)=>{b=obj(b);const ks=Object.hasOwn(BLOCK,b.t)&&BLOCK[b.t];if(!ks)return bad(w,`모르는 블록 ${b.t}`);
    if(!top&&['check','dial','slider','input'].includes(b.t))bad(w,`${b.t} 블록은 개념·따라 하기 장 바로 아래에만`);
    if(['p','h','say','copy','bet','src'].includes(b.t)&&!str(b.x))bad(w,`${b.t} 의 x 는 글`);
    if(b.t==='box'&&!str(b.x)&&!texts(b.x))bad(w,'box 의 x 는 글 또는 글 목록');
    if(['list','help'].includes(b.t)&&!texts(b.items))bad(w,`${b.t} items 는 글 목록`);
    if(b.t==='terms'&&!pairs(b.items,2))bad(w,'terms items 는 [[낱말, 풀이]]');
    if(b.t==='timeline'&&!pairs(b.points,2))bad(w,'timeline points 는 [[큰 글, 작은 글]]');
    if(b.t==='timeline'&&arr(b.points).some(q=>arr(q).slice(0,2).some(x=>String(x).length>9)))bad(w,'timeline 글은 9자까지');
    if(b.t==='reveal')[b.x].flat().forEach((x,i)=>str(x)||block(x,`${w} 안[${i}]`));
    if(b.t==='dial'){const n=arr(b.levels).length,s=b.start??0;if(n<2)bad(w,'dial levels 는 2개 이상 목록');if(!Number.isInteger(s)||s<0||s>=n)bad(w,'dial start 는 0부터 세는 단계 번호')}
    ks.forEach(k=>{if(b[k]==null||b[k]===''||(Array.isArray(b[k])&&!b[k].length))bad(w,`${b.t} 블록에 ${k} 없음`)});
    if(b.t==='check')quizlike(b,w);
    if(b.t==='src'&&!/^https:\/\//.test(b.url))bad(w,'링크는 https 만');
    if(b.t==='pic'){const e=svgErr(String(b.svg));if(e)bad(w,'그림 '+e);if(!/^[-\d.]+( [-\d.]+){3}$/.test(b.vb))bad(w,'그림 vb 는 숫자 4개');
      const V=String(b.vb).split(' ').map(Number);for(const [u] of String(b.svg).matchAll(/<use [^>]*>/g)){const g=k=>+((u.match(new RegExp(` ${k}="([^"]*)"`))||[])[1]||0);if(!/transform/.test(u)&&(g('y')+g('height')>V[1]+V[3]+2||g('x')+g('width')>V[0]+V[2]+2))bad(w,'그림의 캐릭터가 아래나 오른쪽에서 잘림')}}
    if(b.t==='dial')arr(b.levels).forEach((l,i)=>{need(l,['k'],`${w} 단계${i+1}`);blocks(l.b,`${w} 단계${i+1}`)});if(b.t==='dial'&&b.pic){if(obj(b.pic).t!=='pic')bad(w,'dial pic 은 pic 블록');block(b.pic,w)}
    if(['bars','columns'].includes(b.t)&&!arr(b.rows).every(r=>Array.isArray(r))||['bars','columns'].includes(b.t)&&!arr(b.rows).every(r=>str(r[0])&&Number.isFinite(r[1])))bad(w,`${b.t} rows 는 [이름, 숫자, 표시]`);
    if(b.t==='slider'&&!['min','max','step','value'].every(k=>Number.isFinite(b[k])))bad(w,'slider 숫자 칸');
    if(b.t==='slider'&&!arr(b.bands).every(x=>Number.isFinite(x.to)&&str(x.x)))bad(w,'slider bands 는 {to,x}')};
  const blocks=(bs,w,top)=>{if(!Array.isArray(bs)||!bs.length)return bad(w,'블록이 비었음');bs.forEach((b,i)=>block(b,`${w}[${i}]`,top))};

  if(L.v!==1)bad('v','1 이어야 함');need(L,['title','sum','rq','ra'],'수업');
    const now=/[+Z]/.test(String(L.made).slice(10))?Date.parse(L.made):NaN;if(!now)bad('made','2026-12-25T01:20:00+09:00 꼴');
  const seoul=t=>new Date(t+9*H).toISOString().slice(0,10);
  if(!now||seoul(now)!==L.date)bad('date','made 의 한국 날짜와 같은 YYYY-MM-DD 여야 함');

  const past=arr(obj(ix).days).filter(d=>d.date<L.date).sort((a,b)=>a.date<b.date?1:-1).slice(0,KEEP),seen=past.flatMap(d=>arr(d.items).map(x=>({...x,d:d.date}))),mine=[],names=[];
  const fresh=(n,w)=>{
    need(n,['t','at','src','url'],w);if(typeof n.read!=='boolean')bad(w,'read 는 true/false (원문을 읽었는지)');
    if(!/^https:\/\//.test(n.url))bad(w,'링크는 https 만');
    // late: 24시간 안 소식이 없을 때만, 아직 다루지 않은 7일 안 소식을 밝히고 쓴다
    const a=String(n.at),age=(week,day)=>{if(week)bad(w,`${a} 는 7일 밖의 소식`);else if(day&&n.late!==true)bad(w,`${a} 는 24시간 밖의 소식. 24시간 안 소식이 정말 없으면 late:true`);else if(!day&&n.late)bad(w,'24시간 안 소식에는 late 를 쓰지 않음')};
    if(/^\d{4}-\d\d-\d\d$/.test(a)){if(now)a>seoul(now)?bad(w,'at 이 미래'):age(a<seoul(now-7*24*H),a<seoul(now-24*H))}
    else{const t=/T.*([+-]\d\d:\d\d|Z)$/.test(a)?Date.parse(a):NaN;if(!t)bad(w,'at 은 날짜 또는 시간대가 붙은 시각');else if(t>now+6e5)bad(w,'at 이 미래');else age(t<now-7*24*H,t<now-25*H)}
    const u=norm(n.url);if(mine.includes(u))bad(w,'오늘 자료 안에서 주소 중복');mine.push(u);
    const same=seen.find(s=>u&&norm(s.url)===u),like=!str(n.follow)&&seen.find(s=>alike(s.t,n.t)>.6);
    if(same)bad(w,`${same.d} "${same.t}" 와 주소까지 중복. 새 진전이면 그것을 다룬 새 기사를 쓰기`);else if(like)bad(w,`${like.d} "${like.t}" 와 중복. 새 진전이면 follow 에 바뀐 점을 적기`);
    if(names.some(t=>alike(t,n.t)>.6))bad(w,'오늘 자료 안에서 제목 중복');names.push(n.t)};

  const N=obj(L.news),it=arr(N.items);if(it.length<3)bad('news.items','AI 소식 3개 이상');
  if(N.hero)block(N.hero,'news.hero');else bad('news.hero','그림 없음');
  it.forEach((n,i)=>{const w=`AI 소식${i+1}`;n=obj(n);if(n.none)bad(w,'AI 에는 none 을 쓸 수 없음');fresh(n,w);blocks(n.body,w)});
  need(N.bet,['q','msg'],'news.bet');if(arr(obj(N.bet).o).length<2)bad('news.bet','보기 2개 이상');
  const pages=(p,w,min)=>{p=arr(p);if(p.length<min)bad(w,`${min}장 이상`);p.forEach((x,i)=>{need(x,['t'],`${w}${i+1}`);blocks(obj(x).b,`${w}${i+1}`,true)})};
  pages(L.con,'개념',6);pages(L.prac,'따라 하기',5);
  if(arr(L.con).flatMap(p=>arr(obj(p).b)).filter(b=>obj(b).t==='check').length<2)bad('개념','이해 확인(check) 2개 이상');
  const deep=(o,min,w)=>{const n=len(o);if(n<min)bad(w,`설명이 얕음. ${n}글자, ${min}글자 이상으로 자세히`)};
  deep(L.con,2000,'개념');deep(L.prac,1000,'따라 하기');deep(L.coach,1000,'coach');arr(L.fields).forEach(f=>deep(obj(f).def,130,(obj(f).n||'분야')+' 개념'));
  const cb=arr(L.con).map(p=>arr(obj(p).b).map(obj));
  if(cb.filter(b=>b.some(x=>x.t==='pic'||x.pic)).length<4)bad('개념','직접 그린 그림(pic)이 있는 장 4장 이상');
  if(!cb.flat().some(x=>x.t==='dial'||x.t==='slider'))bad('개념','만져 보는 dial 이나 slider 1개 이상');
  // 지난 소식을 오늘 일처럼 쓰지 않는다
  const all=x=>JSON.stringify(x)||'';[...arr(obj(L.news).items),...arr(L.fields)].map(obj).filter(n=>n.late).forEach(n=>{const m=all(n).match(TODAY);if(m)bad(n.t,`late 소식인데 "${m[0]}". 실제 날짜로 쓰기`);});
  if(obj(arr(obj(L.news).items)[0]).late){const m=all([L.title,L.sum,L.rq,L.ra,L.con,L.prac,L.quiz]).match(TODAY);if(m)bad('수업',`큰 소식이 late 인데 "${m[0]}". 실제 날짜로 쓰기`)}
  // 적힌 요일을 실제 달력과 맞춘다. 연말연시는 수업 날짜에 가까운 해로 본다
  if(now)for(const m of all(L).matchAll(/(\d{1,2})월 (\d{1,2})일 ?(?:\(([일월화수목금토])\)|([일월화수목금토])요일)/g)){const y=+String(L.date).slice(0,4),d=[y-1,y,y+1].map(v=>Date.UTC(v,m[1]-1,+m[2])).sort((p,q)=>Math.abs(p-now)-Math.abs(q-now))[0],r='일월화수목금토'[new Date(d).getUTCDay()];if(r!==(m[3]||m[4]))bad('날짜',`${m[0]} 은 실제로 ${r}요일`)}
  const C=obj(L.coach),st=arr(C.steps);need(C,['title','intro'],'coach');if(st.length<3)bad('coach','질문 3개 이상');
  st.forEach((s,i)=>{const w=`coach 질문${i+1}`;need(s,['q','hint'],w);const n=arr(s.o).length;if(n<2)bad(w,'보기 2개 이상');for(const k of ['r','w'])if(s[k]&&arr(s[k]).length!==n)bad(w,`${k} 개수가 보기와 다름`)});
  if(!arr(C.results).length||!arr(C.results).some(r=>r.min===0))bad('coach','min 0 인 결과 필요');arr(C.results).forEach((r,i)=>{blocks(obj(r).b,`coach 결과${i+1}`);for(const m of JSON.stringify(obj(r).b||'').matchAll(/\{(\d+)\}/g))if(+m[1]>=st.length)bad(`coach 결과${i+1}`,`{${m[1]}} 에 해당하는 질문이 없음 (0부터 셈)`)});

  const F=arr(L.fields);if(F.map(f=>obj(f).n).join()!==FIELDS.join())bad('fields','순서대로 '+FIELDS.join(', '));
  F.forEach(f=>{f=obj(f);const w=f.n||'분야';need(f,['t','when','rq','ra','news','so','term','todo','q','why','again','sum'],w);quizlike(f,w);blocks(f.def,w+' 개념');if(f.pic)block(f.pic,w+' 그림',obj(f.pic).t==='slider');if(!f.none)fresh(f,w)});
  const Q=arr(L.quiz);if(Q.length<5)bad('quiz','5문제 이상');Q.forEach((q,i)=>{need(q,['q','hint','why'],`퀴즈${i+1}`);quizlike(obj(q),`퀴즈${i+1}`)});

  arr(L.facts).forEach(f=>{need(f,['k','v','asOf','url'],'facts');const p=past.map(d=>arr(d.facts).find(x=>x.k===f.k)).find(Boolean);if(p&&p.v!==f.v&&!str(f.changed))bad('facts',`${f.k} 가 지난번 ${p.v}, 오늘 ${f.v}. 원문을 다시 확인하고 정말 바뀌었으면 changed 에 언제·왜를 적기`)});
  arr(L.calc).forEach(c=>{try{const v=calc(c.f);if(!Number.isFinite(c.r))throw Error('r 은 숫자');const dec=(String(c.r).split('.')[1]||'').length;if(Math.abs(v-c.r)>Math.max(Math.abs(v)*5e-3,dec?.5*10**-dec:0,1e-9)+1e-12)bad('calc',`계산 틀림 ${c.f} = ${v}, 적은 값 ${c.r}`)}catch(e){bad('calc','계산 '+e.message)}});
  (function walk(x,w,k){if(typeof x==='string'){if(k!=='svg'&&/<\/?[a-zA-Z][^>]*>/.test(x))bad(w,'글 안에 HTML 태그')}else if(x&&typeof x==='object')Object.entries(x).forEach(([k,v])=>walk(v,w?`${w}.${k}`:k,k))})(L,'','');
  return E}

export function pack(L,ix){
  const items=[...L.news.items.map(n=>({n:'AI',t:n.t,url:n.url})),...L.fields.map(f=>({n:f.n,t:f.t,url:f.none?'':f.url,sum:f.sum,term:f.term}))];
  const facts=[...arr(L.facts)].map(({k,v,asOf,url})=>({k,v,asOf,url}));
  const old=arr(obj(ix).days).filter(d=>d.date!==L.date);
  // 오늘 다루지 않은 사실도 이어 간다
  const prev=old.filter(d=>d.date<L.date).sort((a,b)=>a.date<b.date?1:-1)[0];arr(prev?.facts).forEach(f=>facts.some(x=>x.k===f.k)||facts.push(f));
  const days=[...old,{date:L.date,title:L.title,items,facts}].sort((a,b)=>a.date<b.date?1:-1);
  return {v:1,days:days.map((d,i)=>i<KEEP?d:{date:d.date,title:d.title})}}

if(typeof process!=='undefined'&&process.argv?.[1]?.endsWith('lesson.mjs')){
  const {readFileSync,writeFileSync}=await import('node:fs');
  const [,,cmd,a,b]=process.argv,J=f=>JSON.parse(readFileSync(f,'utf8'));let L,I;
  try{L=J(a);I=J(b)}catch(e){console.log('파일을 읽을 수 없음: '+e.message);process.exit(1)}
  if(!arr(obj(I).days).length){console.log('index.json 의 days 가 비었거나 깨졌음. 아티팩트에서 다시 받기');process.exit(1)}
  const e=check(L,I);if(!(Math.abs(Date.now()-Date.parse(L.made))<3*H))e.unshift('made: 지금 시각과 3시간 넘게 다름');
  if(Date.parse(L.made)>Date.now()+6e5)e.unshift('made: 아직 오지 않은 시각. date 로 확인한 지금 시각을 쓰기');
  if(e.length){console.log(`오류 ${e.length}개\n`+e.join('\n'));process.exit(1)}
  if(cmd==='pack'){writeFileSync(b,JSON.stringify(pack(L,I),null,1));console.log('목록 갱신 완료')}else console.log('검사 통과')}
