/* AI-Native KPI 시뮬레이터 모델 — 주 단위 결정론적 흐름 모델.
   세 시나리오를 같은 입력으로 돌린다: 0 = AI 없음, 1 = inner loop 만, 2 = inner + outer loop.
   모든 계수는 사용자가 넣는 가정이다. 측정값이 아니다. */
var PARAMS = [
  // key, 그룹, 이름, 최소, 최대, 간격, 기본값, 단위, 설명
  ['N', 'team', '개발자 수', 2, 60, 1, 10, '명', '한 과제에서 코드를 쓰는 사람 수'],
  ['H', 'team', '1인당 주간 실작업 시간', 15, 40, 1, 30, '시간', '회의·휴가를 뺀 시간'],
  ['A0', 'team', '변경 1건 코딩 시간', 1, 30, 0.5, 8, '시간', '코드와 단위시험 작성. AI 없이 걸리는 시간'],
  ['O0', 'team', '변경 1건 비코딩 시간', 0, 30, 0.5, 6, '시간', '요구 분석·설계·추적 링크·문서'],
  ['R0', 'team', '변경 1건 리뷰 시간', 0.25, 10, 0.25, 2, '시간', '사람이 리뷰하는 데 드는 시간'],
  ['rho', 'team', '리뷰에 쓰는 시간 비율', 5, 50, 1, 15, '%', '전체 실작업 시간 중 리뷰 몫'],
  ['a', 'inner', 'AI 사용 비율', 0, 100, 5, 70, '%', '전체 변경 중 코드 agent로 만든 비율'],
  ['s', 'inner', 'AI 코딩 속도 배수', 0.6, 3, 0.05, 1.3, '배', '1보다 작으면 AI를 쓸 때 오히려 느린 경우'],
  ['k', 'inner', 'AI 변경의 리뷰 부담 증가', 0, 150, 5, 30, '%', 'PR이 커지고 낯선 코드가 늘어 리뷰가 길어지는 정도'],
  ['q', 'inner', 'AI 변경의 결함 배수', 0.5, 3, 0.05, 1.3, '배', '사람이 쓴 변경 대비 결함이 들어가는 비율'],
  ['d0', 'quality', '변경 1건당 결함 수', 0, 1, 0.01, 0.2, '개', '사람이 쓴 변경 기준'],
  ['cr', 'quality', '리뷰 결함 검출율', 0, 95, 5, 40, '%', ''],
  ['ct', 'quality', '시험 결함 검출율', 0, 95, 5, 60, '%', ''],
  ['w', 'quality', '내부 검출 결함 수정 시간', 0.5, 20, 0.5, 4, '시간', ''],
  ['we', 'quality', '유출 결함 수정 시간', 1, 80, 1, 16, '시간', '시험을 빠져나간 결함 1건의 처리 비용'],
  ['eh', 'trace', '사람 링크 존재율', 50, 100, 1, 92, '%', '사람이 만든 변경에 링크가 달려 있을 확률'],
  ['ph', 'trace', '사람 링크 정확율', 30, 100, 1, 85, '%', '링크가 있고 내용도 맞을 확률'],
  ['ea', 'trace', 'AI 링크 존재율', 50, 100, 1, 98, '%', 'agent가 만든 변경에 링크가 달려 있을 확률'],
  ['pa', 'trace', 'AI 링크 정확율', 30, 100, 1, 75, '%', '링크가 있고 내용도 맞을 확률'],
  ['c', 'trace', '주간 요구 변경율', 0, 15, 0.5, 3, '%', '매주 연결된 항목 중 상위가 바뀌는 비율'],
  ['hf', 'trace', '사람이 낡은 링크를 찾아 고치는 비율', 0, 60, 5, 10, '%/주', '도구 없이 눈으로 찾는 경우'],
  ['g', 'outer', '게이트의 링크 오류 검출율', 0, 100, 5, 80, '%', 'outer loop agent가 틀린 링크를 잡는 비율'],
  ['co', 'outer', 'outer loop 결함 검출율', 0, 80, 5, 30, '%', '리뷰 뒤, 시험 앞에서 추가로 잡는 비율'],
  ['os', 'outer', '비코딩 시간 절감', 0, 70, 5, 30, '%', '추적표·보고 자동화로 줄어드는 몫'],
  ['rs', 'outer', '리뷰 시간 절감', 0, 60, 5, 20, '%', 'agent 사전 리뷰로 줄어드는 몫'],
  ['fp', 'outer', '게이트 오탐율', 0, 50, 1, 10, '%', '문제없는 변경을 막는 비율. 건당 30분 확인'],
  ['u', 'outer', 'suspect 주간 해소율', 10, 100, 5, 80, '%', '표시된 suspect 중 그 주에 처리하는 비율'],
  ['weeks', 'team', '기간', 8, 52, 1, 26, '주', '']
];

var PRESETS = {
  mid: { label: '기본', set: {} },
  slow: { label: '느려지는 경우', set: { s: 0.85, k: 40, q: 1.3 } },
  fast: { label: '빨라지는 경우', set: { s: 2.25, k: 20, q: 1.0 } },
  base100: { label: '현재 100% 기준선', set: { eh: 100, ea: 100 } },
  flood: { label: '리뷰가 막히는 경우', set: { s: 2.25, k: 90, q: 1.5, a: 90 } }
};

function defaults() {
  var p = {};
  PARAMS.forEach(function (r) { p[r[0]] = r[6]; });
  return p;
}

function simulate(p, scen) {
  var a = scen === 0 ? 0 : p.a / 100;
  var outer = scen === 2 ? 1 : 0;
  var rho = p.rho / 100;
  var A = p.A0 * ((1 - a) + a / p.s);
  var O = p.O0 * (1 - outer * p.os / 100);
  var R = p.R0 * (1 + a * p.k / 100) * (1 - outer * p.rs / 100);
  var total = p.N * p.H;
  var d = p.d0 * ((1 - a) + a * p.q);
  var cr = p.cr / 100, ct = p.ct / 100, co = outer * p.co / 100;
  var ex = (1 - a) * p.eh / 100 + a * p.ea / 100;
  var va = Math.min(ex, (1 - a) * p.ph / 100 + a * p.pa / 100);
  var g = p.g / 100, c = p.c / 100, hf = p.hf / 100, u = p.u / 100, fp = p.fp / 100;

  var queue = 0, overhead = 0;
  var T = 0, V = 0, E = 0, F = 0, M = 0, escCum = 0;
  var rows = [];
  for (var t = 1; t <= p.weeks; t++) {
    var authCap = Math.max(0, total * (1 - rho) - overhead) / (A + O);
    var revCap = total * rho / R;
    queue += authCap;
    var merged = Math.min(queue, revCap);
    queue -= merged;
    var lead = 1 + (merged > 0 ? queue / merged : 0);

    // 결함 흐름: 리뷰 -> outer loop -> 시험 -> 유출
    var inj = merged * d;
    var byReview = inj * cr;
    var rem = inj - byReview;
    var byOuter = rem * co; rem -= byOuter;
    var byTest = rem * ct; rem -= byTest;
    var escaped = rem;
    escCum += escaped;
    var cost = (byReview + byOuter + byTest) * p.w + escaped * p.we;

    // 추적 흐름
    var newValid, newBad, newMissing;
    if (outer) {
      var bad = merged * (1 - va);           // 없거나 틀린 링크
      var caught = bad * g;                  // 게이트가 잡아 고침 (건당 1시간)
      newValid = merged * va + caught;
      newBad = bad - caught;                 // 존재는 강제되지만 내용이 틀린 채 통과
      newMissing = 0;
      cost += caught * 1 + merged * fp * 0.5;
    } else {
      newValid = merged * va;
      newBad = merged * (ex - va);
      newMissing = merged * (1 - ex);
    }
    var stale = V * c;                       // 상위 요구가 바뀌어 낡은 링크
    V -= stale;
    if (outer) {
      F += stale;                            // hash 비교로 전부 suspect 표시
      var solved = F * u; F -= solved; V += solved; cost += solved * 0.5;
    } else {
      E += stale;                            // 아무도 모르는 채로 남음
    }
    var found = E * hf; E -= found; V += found; cost += found * 1;
    V += newValid; E += newBad; M += newMissing; T += merged;

    overhead = cost;                         // 다음 주 코딩 여력을 깎는다
    var newValidRate = merged > 0 ? newValid / merged : 0;
    rows.push({
      week: t,
      merged: merged,
      lead: lead,
      queue: queue,
      escaped: escaped,
      escCum: escCum,
      rework: cost / total * 100,
      exist: T > 0 ? (V + E + F) / T * 100 : 0,
      valid: T > 0 ? V / T * 100 : 0,
      suspect: F,
      hidden: E,
      verified: merged * newValidRate * (1 - (merged > 0 ? escaped / merged : 0))
    });
  }
  return rows;
}

function summarize(rows) {
  var n = Math.min(4, rows.length), tail = rows.slice(-n), o = {};
  ['merged', 'lead', 'rework', 'verified', 'escaped'].forEach(function (k) {
    o[k] = tail.reduce(function (s, r) { return s + r[k]; }, 0) / n;
  });
  var last = rows[rows.length - 1];
  o.exist = last.exist; o.valid = last.valid; o.suspect = last.suspect; o.hidden = last.hidden;
  o.escCum = last.escCum; o.queue = last.queue;
  return o;
}

if (typeof module !== 'undefined') module.exports = { PARAMS: PARAMS, PRESETS: PRESETS, defaults: defaults, simulate: simulate, summarize: summarize };
