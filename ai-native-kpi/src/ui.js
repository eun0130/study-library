(function () {
  var SCEN = [
    { name: 'AI 없음', v: '--s0' },
    { name: 'inner loop만', v: '--s1' },
    { name: 'inner + outer loop', v: '--s2' }
  ];
  var GROUPS = [['team', '팀과 작업량'], ['inner', 'Inner loop (개발자 코드 agent)'], ['quality', '결함'],
    ['trace', '추적 링크'], ['outer', 'Outer loop (독립 검사 agent)']];
  var CHARTS = [
    ['verified', '검증 완료 처리량', '건/주. 링크가 맞고 결함이 새지 않은 변경', 1],
    ['lead', '리드타임', '주. 리뷰 대기열이 쌓이면 늘어납니다', 1],
    ['valid', '유효 추적율', '%. 지금도 내용이 맞는 링크의 비율', 0],
    ['escCum', '유출 결함 누적', '건. 시험을 빠져나간 결함', 1]
  ];
  var NOTES = {
    mid: '설명용 중간값입니다. 속도 배수 1.3.',
    slow: '속도 배수 0.85. METR 2025 무작위 대조 실험에서 숙련 개발자가 AI를 쓸 때 19% 더 걸린 결과를 옮긴 값입니다.',
    fast: '속도 배수 2.25. Peng 외 2023 실험에서 Copilot 사용 집단이 과제를 55.8% 빨리 끝낸 결과를 옮긴 값입니다. 단일 과제 실험이라 실제 과제 전체에는 그대로 맞지 않습니다.',
    base100: '추적성 KPI가 이미 100%인 조직을 옮긴 값입니다. 링크 존재율만 100%로 두었고, 링크 정확율은 아직 잰 적이 없어 가정값 그대로입니다. 존재율 100%와 유효 추적율의 차이를 보세요.',
    flood: '코딩은 빨라졌는데 PR이 커지고 리뷰 부담이 90% 늘어난 경우입니다. 리뷰 부담 값은 설명용입니다.'
  };
  var KEY = 'ai-native-kpi-sim-v1';
  var p = defaults(), preset = 'mid';
  try { var sv = JSON.parse(localStorage.getItem(KEY) || 'null'); if (sv && sv.p) { Object.keys(p).forEach(function (k) { if (typeof sv.p[k] === 'number') p[k] = sv.p[k]; }); preset = sv.preset || ''; } } catch (e) {}
  function save() { try { localStorage.setItem(KEY, JSON.stringify({ p: p, preset: preset })); } catch (e) {} }
  function $(id) { return document.getElementById(id); }
  function el(tag, cls, text) { var e = document.createElement(tag); if (cls) e.className = cls; if (text != null) e.textContent = text; return e; }
  var NS = 'http://www.w3.org/2000/svg';
  function sv_(tag, at) { var e = document.createElementNS(NS, tag); for (var k in at) e.setAttribute(k, at[k]); return e; }
  function fmt(x, d) { return x.toFixed(d == null ? 1 : d); }

  // 범례
  SCEN.forEach(function (s) { var sp = el('span'); var sw = el('i', 'sw'); sw.style.background = 'var(' + s.v + ')'; sp.appendChild(sw); sp.appendChild(document.createTextNode(s.name)); $('legend').appendChild(sp); });

  // 프리셋
  Object.keys(PRESETS).forEach(function (k) {
    var b = el('button', 'btn', PRESETS[k].label); b.type = 'button'; b.id = 'preset-' + k;
    b.addEventListener('click', function () { p = defaults(); Object.keys(PRESETS[k].set).forEach(function (x) { p[x] = PRESETS[k].set[x]; }); preset = k; syncInputs(); run(); });
    $('presets').appendChild(b);
  });

  // 입력
  var inputs = {};
  GROUPS.forEach(function (g) {
    var box = el('div', 'grp'); box.appendChild(el('h3', '', g[1]));
    PARAMS.filter(function (r) { return r[1] === g[0]; }).forEach(function (r) {
      var f = el('div', 'fld'), lab = el('label'), out = el('output');
      lab.htmlFor = 'in-' + r[0]; lab.appendChild(el('span', '', r[2])); lab.appendChild(out);
      var inp = el('input'); inp.type = 'range'; inp.id = 'in-' + r[0]; inp.min = r[3]; inp.max = r[4]; inp.step = r[5];
      inp.addEventListener('input', function () { p[r[0]] = parseFloat(inp.value); preset = ''; out.textContent = inp.value + ' ' + r[7]; run(); });
      f.appendChild(lab); f.appendChild(inp); if (r[8]) f.appendChild(el('small', '', r[8]));
      box.appendChild(f); inputs[r[0]] = { inp: inp, out: out, unit: r[7] };
    });
    $('groups').appendChild(box);
  });
  function syncInputs() { Object.keys(inputs).forEach(function (k) { inputs[k].inp.value = p[k]; inputs[k].out.textContent = p[k] + ' ' + inputs[k].unit; }); }
  $('reset').addEventListener('click', function () { p = defaults(); preset = 'mid'; syncInputs(); run(); });

  function delta(v, base, goodUp) {
    if (!base) return null;
    var pc = (v - base) / base * 100, s = el('small', '', (pc >= 0 ? '+' : '') + fmt(pc, 0) + '%');
    if (Math.abs(pc) >= 1) s.className = (pc > 0) === goodUp ? 'up' : 'down';
    return s;
  }

  function drawChart(host, def, runs) {
    host.textContent = '';
    host.appendChild(el('h3', '', def[1])); host.appendChild(el('p', '', def[2]));
    var W = 320, Hh = 190, L = 34, Rr = 44, T = 10, B = 22, n = runs[0].length;
    var max = 0; runs.forEach(function (r) { r.forEach(function (x) { if (x[def[0]] > max) max = x[def[0]]; }); });
    if (def[0] === 'valid') max = 100;
    if (max <= 0) max = 1;
    var step = Math.pow(10, Math.floor(Math.log10(max))); if (max / step < 2) step /= 5; else if (max / step < 5) step /= 2;
    var top = Math.ceil(max / step - 1e-9) * step;
    var X = function (i) { return L + (W - L - Rr) * (n > 1 ? i / (n - 1) : 0); };
    var Y = function (v) { return T + (Hh - T - B) * (1 - v / top); };
    var svg = sv_('svg', { viewBox: '0 0 ' + W + ' ' + Hh, role: 'img', 'aria-label': def[1] + ' 주별 그래프' });
    for (var v = 0; v <= top + 1e-9; v += step) {
      svg.appendChild(sv_('line', { x1: L, x2: W - Rr, y1: Y(v), y2: Y(v), 'class': 'gridl' }));
      var t = sv_('text', { x: L - 5, y: Y(v) + 3, 'text-anchor': 'end', 'class': 'axt' }); t.textContent = +v.toFixed(2); svg.appendChild(t);
    }
    [0, Math.floor((n - 1) / 2), n - 1].forEach(function (i) { var t = sv_('text', { x: X(i), y: Hh - 6, 'text-anchor': 'middle', 'class': 'axt' }); t.textContent = (i + 1) + '주'; svg.appendChild(t); });
    var ends = [];
    runs.forEach(function (r, si) {
      var d = r.map(function (x, i) { return (i ? 'L' : 'M') + X(i).toFixed(1) + ' ' + Y(x[def[0]]).toFixed(1); }).join(' ');
      svg.appendChild(sv_('path', { d: d, fill: 'none', stroke: 'var(' + SCEN[si].v + ')', 'stroke-width': 2, 'stroke-linejoin': 'round' }));
      ends.push({ si: si, v: r[n - 1][def[0]], y: Y(r[n - 1][def[0]]) });
    });
    // 끝 라벨이 겹치지 않게 벌린다
    ends.sort(function (a, b) { return a.y - b.y; });
    for (var i = 1; i < ends.length; i++) if (ends[i].y - ends[i - 1].y < 11) ends[i].y = ends[i - 1].y + 11;
    var over = ends[ends.length - 1].y - (Hh - B); if (over > 0) ends.forEach(function (e) { e.y -= over; });
    ends.forEach(function (e) {
      svg.appendChild(sv_('circle', { cx: W - Rr + 6, cy: e.y, r: 3, fill: 'var(' + SCEN[e.si].v + ')' }));
      var t = sv_('text', { x: W - Rr + 12, y: e.y + 3.5, 'class': 'endl' }); t.textContent = fmt(e.v, def[3]); svg.appendChild(t);
    });
    var cross = sv_('line', { y1: T, y2: Hh - B, 'class': 'cross', visibility: 'hidden' }); svg.appendChild(cross);
    host.appendChild(svg);
    var tip = el('div', 'tip'); tip.hidden = true; host.appendChild(tip);
    function move(ev) {
      var bb = svg.getBoundingClientRect(), x = (ev.clientX - bb.left) / bb.width * W;
      var i = Math.max(0, Math.min(n - 1, Math.round((x - L) / (W - L - Rr) * (n - 1))));
      cross.setAttribute('x1', X(i)); cross.setAttribute('x2', X(i)); cross.setAttribute('visibility', 'visible');
      tip.textContent = ''; tip.appendChild(el('div', 'wk', (i + 1) + '주차'));
      runs.forEach(function (r, si) { var row = el('div'), nm = el('span'), sw = el('i', 'sw'); sw.style.background = 'var(' + SCEN[si].v + ')'; nm.appendChild(sw); nm.appendChild(document.createTextNode(' ' + SCEN[si].name)); row.appendChild(nm); row.appendChild(el('b', '', fmt(r[i][def[0]], def[3]))); tip.appendChild(row); });
      tip.hidden = false;
      var px = X(i) / W * bb.width; tip.style.top = (svg.offsetTop + 8) + 'px';
      if (px > bb.width / 2) { tip.style.left = 'auto'; tip.style.right = (bb.width - px + 10) + 'px'; } else { tip.style.right = 'auto'; tip.style.left = (px + 10) + 'px'; }
    }
    svg.addEventListener('pointermove', move); svg.addEventListener('pointerdown', move);
    svg.addEventListener('pointerleave', function () { tip.hidden = true; cross.setAttribute('visibility', 'hidden'); });
  }

  var chartHosts = CHARTS.map(function () { var h = el('div', 'chart'); $('charts').appendChild(h); return h; });

  function run() {
    save();
    Object.keys(PRESETS).forEach(function (k) { $('preset-' + k).setAttribute('aria-pressed', preset === k ? 'true' : 'false'); });
    $('preset-note').textContent = preset ? NOTES[preset] : '직접 고른 가정입니다.';
    var runs = [0, 1, 2].map(function (s) { return simulate(p, s); });
    var S = runs.map(summarize);
    var rowsDef = [
      ['merge 건수', '건/주', 'merged', 1, true],
      ['검증 완료 처리량', '건/주. 링크가 맞고 결함이 새지 않은 것', 'verified', 1, true],
      ['리드타임', '주', 'lead', 1, false],
      ['재작업 비율', '전체 시간 중 %', 'rework', 1, false],
      ['유출 결함 누적', '건', 'escCum', 1, false],
      ['링크 존재율', '%. 지금 보고하는 추적성', 'exist', 1, true],
      ['유효 추적율', '%. 지금도 내용이 맞는 링크', 'valid', 1, true],
      ['숨은 불일치', '건. 있지만 틀리거나 낡은 링크', 'hidden', 0, false],
      ['열린 suspect', '건. 표시되어 처리 대기 중', 'suspect', 0, null]
    ];
    var tb = $('sum'); tb.textContent = '';
    var hr = el('tr'); hr.appendChild(el('th', '', '지표')); SCEN.forEach(function (s) { var th = el('th'); var sw = el('i', 'sw'); sw.style.background = 'var(' + s.v + ')'; sw.style.marginRight = '6px'; th.appendChild(sw); th.appendChild(document.createTextNode(s.name)); hr.appendChild(th); }); tb.appendChild(hr);
    rowsDef.forEach(function (rd) {
      var tr = el('tr'), td0 = el('td', '', rd[0]); td0.appendChild(el('small', '', rd[1])); tr.appendChild(td0);
      S.forEach(function (s, i) { var td = el('td', '', fmt(s[rd[2]], rd[3])); if (i > 0 && rd[4] !== null) { var d = delta(s[rd[2]], S[0][rd[2]], rd[4]); if (d) td.appendChild(d); } tr.appendChild(td); });
      tb.appendChild(tr);
    });
    // 읽는 법
    var rd = $('read'); rd.textContent = '';
    var g1 = (S[1].merged / S[0].merged - 1) * 100, gv1 = (S[1].verified / S[0].verified - 1) * 100, gv2 = (S[2].verified / S[0].verified - 1) * 100;
    var lines = [];
    lines.push('inner loop만 쓰면 merge 건수는 ' + (g1 >= 0 ? '+' : '') + fmt(g1, 0) + '%, 검증 완료 처리량은 ' + (gv1 >= 0 ? '+' : '') + fmt(gv1, 0) + '% 입니다. 두 숫자의 차이가 "겉보기 생산성"과 "쓸 수 있는 결과"의 차이입니다.');
    lines.push('링크 존재율은 ' + fmt(S[1].exist, 0) + '% 로 보이지만 유효 추적율은 ' + fmt(S[1].valid, 0) + '% 입니다. 숨은 불일치 ' + fmt(S[1].hidden, 0) + '건은 기존 "추적성 100%" KPI로는 보이지 않습니다.');
    lines.push('outer loop를 붙이면 검증 완료 처리량이 AI 없음 대비 ' + (gv2 >= 0 ? '+' : '') + fmt(gv2, 0) + '%, 유효 추적율 ' + fmt(S[2].valid, 0) + '% 가 됩니다. 이 차이는 게이트 검출율 ' + p.g + '% 와 절감율 가정에서 나옵니다.');
    if (S[1].lead > 1.5 || S[2].lead > 1.5) lines.push('리드타임이 늘고 있습니다. 코딩이 빨라져도 리뷰 가능 건수가 그대로면 대기열만 쌓입니다. "리뷰에 쓰는 시간 비율"을 올려 보세요.');
    if (p.s < 1) lines.push('속도 배수가 1보다 작습니다. 이 경우 inner loop만으로는 처리량이 줄어듭니다.');
    lines.forEach(function (t) { rd.appendChild(el('li', '', t)); });

    CHARTS.forEach(function (c, i) { drawChart(chartHosts[i], c, runs); });

    var wt = $('weekly'); wt.textContent = '';
    var h = el('tr'); h.appendChild(el('th', '', '주'));
    CHARTS.forEach(function (c) { SCEN.forEach(function (s, si) { h.appendChild(el('th', '', c[1] + ' ' + (si + 1))); }); }); wt.appendChild(h);
    for (var i = 0; i < runs[0].length; i++) {
      var tr = el('tr'); tr.appendChild(el('td', '', (i + 1) + '주'));
      CHARTS.forEach(function (c) { runs.forEach(function (r) { tr.appendChild(el('td', '', fmt(r[i][c[0]], c[3]))); }); });
      wt.appendChild(tr);
    }
    var cap = el('tr'), ctd = el('td', '', '열 번호: 1 = AI 없음, 2 = inner loop만, 3 = inner + outer loop'); ctd.colSpan = 13; ctd.style.textAlign = 'left'; cap.appendChild(ctd); wt.appendChild(cap);
  }
  syncInputs(); run();
})();
