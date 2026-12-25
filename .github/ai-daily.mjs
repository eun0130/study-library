// 새벽 실행이 claude/ 브랜치의 ai-daily-inbox/ 에 넣은 수업을 검사해 사이트(gh-pages)로 옮긴다.
// node ai-daily.mjs <받은 폴더> <사이트의 ai-daily/days> <lesson.mjs>
import {readFileSync,writeFileSync,readdirSync,existsSync,statSync} from 'node:fs';
import {join,resolve} from 'node:path';
import {pathToFileURL} from 'node:url';

const DAY=/^\d{4}-\d\d-\d\d\.json$/,MAX=3e6;

// 하나라도 이상하면 던진다. 아무것도 쓰지 않은 상태로 끝난다
export function accept(inbox,site,check){
  const names=readdirSync(inbox).sort(),odd=names.filter(n=>n!=='index.json'&&!DAY.test(n));
  if(odd.length)throw Error('모르는 파일: '+odd.join(', '));
  if(!names.includes('index.json'))throw Error('index.json 이 없음');
  const raw={},data={};
  for(const n of names){const f=join(inbox,n);if(!statSync(f).isFile()||statSync(f).size>MAX)throw Error(n+' 크기나 종류가 이상함');
    raw[n]=readFileSync(f);data[n]=JSON.parse(raw[n].toString('utf8'))}
  const ix=data['index.json'],days=ix.days;
  if(!Array.isArray(days)||!days.length||!days.every(d=>d&&DAY.test(d.date+'.json')&&typeof d.title==='string'&&d.title&&!/[<>]/.test(d.title)))throw Error('index.json 의 days 가 이상함');
  const dates=days.map(d=>d.date);if(new Set(dates).size!==dates.length)throw Error('index.json 에 같은 날짜가 둘');
  const now=join(site,'index.json'),had=existsSync(now)?JSON.parse(readFileSync(now,'utf8')).days.map(d=>d.date):[];
  const lost=had.filter(d=>!dates.includes(d));if(lost.length)throw Error('지난 수업이 목록에서 빠짐: '+lost.join(', '));
  const none=dates.filter(d=>!raw[d+'.json']&&!existsSync(join(site,d+'.json')));if(none.length)throw Error('수업 파일이 없음: '+none.join(', '));
  for(const n of names.filter(n=>n!=='index.json')){const d=n.slice(0,10),L=data[n];
    if(L.date!==d||!dates.includes(d))throw Error(n+' 의 날짜가 이름이나 목록과 다름');
    const e=check(L,ix);if(e.length)throw Error(`${n} 검사 오류 ${e.length}개\n`+e.join('\n'))}
  const out=names.filter(n=>!existsSync(join(site,n))||!readFileSync(join(site,n)).equals(raw[n]));
  out.forEach(n=>writeFileSync(join(site,n),raw[n]));
  return out}

if(process.argv[1]&&import.meta.url===pathToFileURL(resolve(process.argv[1])).href){
  const [,,inbox,site,tool]=process.argv,{check}=await import(pathToFileURL(resolve(tool)).href);
  try{const o=accept(inbox,site,check);console.log(o.length?'옮김: '+o.join(', '):'바뀐 것 없음')}catch(e){console.error(e.message);process.exit(1)}}
