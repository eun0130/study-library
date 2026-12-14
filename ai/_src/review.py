import re,sys,glob,html,io
sys.stdout=io.TextIOWrapper(sys.stdout.buffer,encoding='utf-8')
slug=sys.argv[1]; mode=sys.argv[2] if len(sys.argv)>2 else 'quiz'
T=lambda x: re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>','',x))).strip()
for p in sorted(glob.glob(f'{slug}/[0-9][0-9].html')):
    s=open(p,encoding='utf-8').read()
    if not p.endswith(('00-head.html','99-tail.html')):
        print('##',p[-7:-5],T(re.search(r'<h2>(.*?)</h2>',s,re.S).group(1)))
    if mode=='quiz':
        for q in re.findall(r'<div class="quiz">(.*?)</div>\s*</div>\s*(?=<div class="quiz">|</div>)',s,re.S):
            print(' Q',T(re.search(r'<p class="q">(.*?)</p>',q,re.S).group(1))[:230])
            for o in re.findall(r'<button class="opt"([^>]*)>(.*?)</button>',q,re.S):
                print('   ','O' if 'data-ok' in o[0] else '-',T(o[1])[:110])
    elif mode=='facts':
        for c in ('hook','chain','case','memo'):
            for m in re.findall(rf'class="{c}"[^>]*>(.*?)</(?:p|ol|div)>\s*(?:</div>)?',s,re.S):
                print(f' [{c}]',T(m)[:700])
    elif mode=='ans':
        for m in re.findall(r'<div class="mission">(.*?)</div>\s*</div>',s,re.S):
            print(' M',T(m)[:900])
