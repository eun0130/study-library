// node --test .github/ai-daily.test.mjs
import test from 'node:test';import assert from 'node:assert/strict';
import {mkdtempSync,mkdirSync,cpSync,readFileSync,writeFileSync,existsSync,readdirSync} from 'node:fs';
import {join,dirname} from 'node:path';import {tmpdir} from 'node:os';import {fileURLToPath} from 'node:url';
import {accept} from './ai-daily.mjs';import {check} from '../ai-daily/tools/lesson.mjs';
const REAL=join(dirname(fileURLToPath(import.meta.url)),'../ai-daily/days'),A='2026-12-24.json',B='2026-12-25.json';
const J=f=>JSON.parse(readFileSync(f,'utf8')),W=(f,x)=>writeFileSync(f,JSON.stringify(x));
function setup(){const d=mkdtempSync(join(tmpdir(),'aid-')),i=join(d,'in'),s=join(d,'site');mkdirSync(i);mkdirSync(s);
  cpSync(join(REAL,A),join(s,A));const ix=J(join(REAL,'index.json'));W(join(s,'index.json'),{v:1,days:ix.days.filter(x=>x.date==='2026-12-24')});
  cpSync(join(REAL,B),join(i,B));W(join(i,'index.json'),{...ix,days:ix.days.filter(x=>x.date<='2026-12-25')});return{i,s}}
const refuse=(f,re)=>{const {i,s}=setup(),before=readFileSync(join(s,'index.json'),'utf8');f(i,s);assert.throws(()=>accept(i,s,check),re);assert.equal(readFileSync(join(s,'index.json'),'utf8'),before);assert(!existsSync(join(s,B)))};
test('새 수업을 바이트 그대로 옮기고 두 번째는 바뀐 것 없음',()=>{const {i,s}=setup();assert.deepEqual(accept(i,s,check),[B,'index.json']);
  assert(readFileSync(join(s,B)).equals(readFileSync(join(REAL,B))));assert.deepEqual(readdirSync(s),[A,B,'index.json']);assert.deepEqual(accept(i,s,check),[])});
test('모르는 파일은 거절',()=>refuse(i=>writeFileSync(join(i,'x.html'),'x'),/모르는 파일/));
test('지난 수업이 빠진 목록은 거절',()=>refuse(i=>{const f=join(i,'index.json'),x=J(f);x.days=x.days.filter(d=>d.date==='2026-12-25');W(f,x)},/빠짐/));
test('파일 없는 날짜는 거절',()=>refuse(i=>{const f=join(i,'index.json'),x=J(f);x.days.push({date:'2026-12-26',title:'없음'});W(f,x)},/수업 파일이 없음/));
test('검사에 걸리는 수업은 거절',()=>refuse(i=>{const f=join(i,B),x=J(f);x.con=[];W(f,x)},/검사 오류/));
test('날짜가 다른 파일은 거절',()=>refuse(i=>{const f=join(i,B),x=J(f);x.date='2026-12-24';W(f,x)},/날짜/));
test('깨진 JSON 은 거절',()=>refuse(i=>writeFileSync(join(i,B),'{'),/JSON|position/));
