"use strict";
const $ = (id) => document.getElementById(id);
const names = ['年化经常性收入', '净收入留存率', '获客回收期', '毛利率', '活跃留存率', '工单达标率'];
const codes = ['ARR', 'NRR', 'CAC', 'GM', 'RET', 'SLA'];
const units = ['万元', '%', '个月', '%', '%', '%'];
const quarters = [...new Set(facts.map(r => r.quarter))];
const areas = ['全部', '华东', '华南', '华北', '西部'], tiers = ['全部', '旗舰版', '标准版', '轻享版'];
const colors = ['#514aca', '#178875', '#b46513'];
const fields = ['quarter', 'area', 'tier', 'mrr', 'opening', 'closing', 'spend', 'newGP', 'revenue', 'cost', 'active', 'kept', 'tickets', 'met'];
const reported = (r) => fields.slice(3).some(k => r[k] != null);
const csvCell = (v) => '"' + String(v ?? '').replace(/"/g, '""') + '"';
let selected = 1, checkpoint = 3, stack = false;
const options = [quarters.slice(4).reverse(), areas, tiers, ['95', '90', '100']];
const labels = ['季度', '区域', '产品线', '预警阈值'];
$('filters').innerHTML = options.map((list, i) => `<select aria-label="${labels[i]}">${list.map(v => `<option value="${v}">${i === 3 ? '预警 < ' + v + '%' : v === '全部' ? v + labels[i] : v}</option>`).join('')}</select>`).join('') + '<button id="export">导出 CSV</button>';
const controls = Array.from(document.querySelectorAll('select'));
const value = (n) => controls[n].value;
function subset(t) {
    return facts.filter(r => r.quarter === quarters[t] && (!controls[1].selectedIndex || r.area === value(1)) && (!controls[2].selectedIndex || r.tier === value(2)));
}
function stats(data) {
    const rows = data.filter(reported);
    const sum = (k) => rows.some(r => r[k] == null) ? NaN : rows.reduce((s, r) => s + r[k], 0);
    const targets = [400 * rows.length, 105, 10, 80, 92, 97];
    const pairs = [[12 * sum('mrr'), 10000], [100 * sum('closing'), sum('opening')],
        [sum('spend'), rows.some(r => r.newGP == null) ? 0 : sum('newGP')],
        [100 * (sum('revenue') - sum('cost')), sum('revenue')],
        [100 * sum('kept'), sum('active')], [100 * sum('met'), sum('tickets')]];
    return pairs.map(([n, d], i) => {
        const x = rows.length && d ? n / d : NaN, goal = targets[i];
        return { x, goal, rate: i === 2 ? (x ? 100 * goal / x : NaN) : 100 * x / goal };
    });
}
function fmt(x) {
    if (!Number.isFinite(x))
        return '—';
    const k = Math.floor(Math.abs(x) * 10 + .500000001);
    return (x < 0 && k ? '-' : '') + (k / 10).toFixed(1);
}
function note(rate, limit, scope) {
    if (!(rate < limit && fmt(rate) === fmt(limit)))
        return '';
    const text = `${scope} · 原值 ${rate.toFixed(3)}% ＜ ${limit}%`;
    return `<small class="precision" role="note" aria-label="${text}">${text}</small>`;
}
function comparison(x, y, target, u) {
    if (!isFinite(x) || !isFinite(y))
        return '<span>其余样本不足</span>';
    const lo = Math.min(x, y, target), hi = Math.max(x, y, target);
    const pos = (v) => hi === lo ? 50 : 6 + 88 * (v - lo) / (hi - lo);
    return `<div class="compare"><div class="row"><span>● 实值 ${fmt(x)}${u}</span><b>◆ 剔除后 ${fmt(y)}${u}</b></div>
 <div class="axis" aria-hidden="true"><i style="left:${pos(target)}%"></i><i style="left:${pos(x)}%"></i><i style="left:${pos(y)}%"></i></div>
 <div class="row"><small>敏感性测算，非因果归因</small><small class="goal">▏目标 ${target}${u}</small></div></div>`;
}
function formula(r) {
    const terms = [['mrr'], ['closing', 'opening'], ['spend', 'newGP'], ['revenue', 'cost'], ['kept', 'active'], ['met', 'tickets']][selected];
    if (terms.some(k => r[k] == null))
        return reason([r]);
    const [a, b] = terms.map(k => r[k]);
    const n = selected === 0 ? a * 12 : selected === 3 ? a - b : a;
    const d = selected === 0 ? 10000 : selected === 3 ? a : b;
    return `分子 ${n} ÷ 分母 ${d}${units[selected] === '%' ? ' × 100%' : ''}`;
}
function change(x, i, label) {
    const v = fmt(x);
    const cls = v === '—' || x === 0 ? 'flat' : (i === 2 ? x < 0 : x > 0) ? 'good' : 'bad';
    const tiny = x !== 0 && v === '0.0';
    const precision = tiny ? '原始变化 ' + x.toPrecision(10) + (units[i] === '%' ? 'pp' : units[i]) : '';
    return `<span>${label} <b title="${precision}" aria-label="${precision || (i === 0 && isFinite(x) ? label + ' ' + v + units[i] : '')}" class="${cls}">${tiny ? (x > 0 ? "↑" : "↓") : ""}${x > 0 && v !== '0.0' ? '+' : ''}${v}${v === '—' || i === 0 ? '' : units[i] === '%' ? 'pp' : units[i]}</b></span>`;
}
const zeroReason = '回收期为零，反向达成率不可计算';
function reason(data) {
    if (selected === 2 && stats(data)[2].x === 0)
        return '回收期为零';
    if (!data.length)
        return '无基期记录';
    if (!data.some(reported))
        return '未报送';
    if (selected === 2 && data.some(r => reported(r) && r.newGP == null))
        return '新客月毛利缺报';
    if (selected === 5 && data.filter(reported).every(r => r.tickets === 0))
        return '无应考核工单';
    return '字段缺失或分母为零';
}
function line(values, goal, mini = false) {
    const w = mini ? 110 : Math.max(240, $('plot').getBoundingClientRect().width), h = mini ? 38 : 181;
    const valid = values.filter(Number.isFinite);
    if (!valid.length && mini)
        return '';
    const left = mini ? 4 : 58, right = w - (mini ? 4 : 25);
    const hi = Math.max(...valid, goal), lo = Math.min(...valid, goal) === hi ? hi - 1 : Math.min(...valid, goal);
    const X = (i) => left + i * (right - left) / 3;
    const Y = (v) => (mini ? 5 : 18) + (hi - v) / (hi - lo || 1) * (h - (mini ? 10 : 52));
    let path = '', dots = '';
    values.forEach((v, i) => {
        if (mini && !Number.isFinite(v))
            return;
        const x = X(i), ok = isFinite(v), y = ok ? Y(v) : 82;
        const label = ok ? fmt(v) + units[selected] : reason(subset(quarters.indexOf(periods[i])));
        if (ok)
            path += (Number.isFinite(values[i - 1]) ? 'L' : 'M') + x + ' ' + y;
        dots += `<g ${mini ? '' : `tabindex="0" role="button" data-point="${i}" aria-label="${periods[i]} ${label}"`}>${mini ? '' : `<rect x="${x - 23}" y="${y - 23}" width="46" height="46" fill="transparent"/>`}${ok ? `<circle cx="${x}" cy="${y}" r="${mini ? 2 : 5}" fill="#564fd4" stroke="white" stroke-width="2"/>` : `<text x="${x}" y="${y + 4}" text-anchor="middle">缺数</text>`}</g>`;
    });
    let grid = mini ? '' : [hi, (hi + lo) / 2, lo].map(v => `<path d="M${left} ${Y(v)} H${right}" stroke="#e6e9f1"/><text x="0" y="${Y(v) + 4}">${fmt(v)}</text>`).join('') +
        periods.map((q, i) => `<text text-anchor="middle" x="${X(i)}" y="175">${q}</text>`).join('') +
        `<path d="M${left} ${Y(goal)} H${right}" stroke="#bd6924" stroke-width="2" stroke-dasharray="6 5"/>`;
    return `<svg class="${mini ? 'spark' : ''}" viewBox="0 0 ${w} ${h}">${grid}<path d="${path}" fill="none" stroke="#564fd4" stroke-linejoin="round" stroke-width="${mini ? 2 : 3}"/>${dots}</svg>`;
}
let periods = [];
let detail = 0, fromSummary = false;
$('drawer').addEventListener('close', () => {
    const trigger = fromSummary ? $('focus').querySelector('button') : $('drivers').querySelectorAll('button')[detail];
    trigger?.focus({ preventScroll: true });
});
function render(keep = false) {
    drawPlot = () => { };
    renderContent(keep);
    localize(document.querySelector('main'));
}
let drawPlot = () => { };
function renderContent(keep = false) {
    if (!keep) {
        checkpoint = 3;
        stack = false;
    }
    if (!$('drawer').hasAttribute('open'))
        $('drawer').replaceChildren();
    const t = quarters.indexOf(value(0)), rows = subset(t), limit = +value(3);
    const hasReports = rows.some(reported);
    $('drivers').hidden = !hasReports;
    $('trend').classList.toggle('empty', !hasReports);
    const history = [t - 3, t - 2, t - 1, t].map(k => stats(subset(k)));
    periods = quarters.slice(t - 3, t + 1);
    const prior = stats(subset(t - 4)), now = history[3], m = now[selected];
    $('focus').innerHTML = '<div class="summary">' + value(0) + ' · ' + codes[selected] + '　' + (selected === 2 && m.x === 0 ? '0.0个月 · ' + zeroReason : reason(rows)) + '</div>';
    $('cards').innerHTML = now.map(({ x, rate }, i) => `<button aria-pressed="${selected === i}" data-metric="${i}">
 <div class="row"><span class="tag">${names[i]} · ${codes[i]}</span><span class="${!isFinite(rate) ? 'flat' : rate < limit ? 'bad' : rate >= 100 ? 'good' : 'flat'}">${!isFinite(rate) ? i === 2 && x === 0 ? '反向分母为零' : '缺数' : rate < limit ? '⚠ 预警' : rate >= 100 ? '达标' : '观察'}</span></div>
 <div class="row"><div class="num">${fmt(x)}<span class="unit">${isFinite(x) ? units[i] : ""}</span></div>${hasReports ? line(history.map(h => h[i].x), now[i].goal, true) : ''}</div>
 <div class="pair"><span>达成 <b>${fmt(rate)}${isFinite(rate) ? '%' : ''}</b></span>${change(x - prior[i].x, i, '同比')}${change(x - history[2][i].x, i, '环比')}</div>${note(rate, limit, '汇总达成')}</button>`).join('');
    if (!hasReports) {
        $('trend').innerHTML = '<h2>暂无可用数据</h2><p>该切片未报送，请调整条件或重置。</p><button id="clear">↺ 重置</button>';
        $('clear').onclick = () => { $('reset').click(); $('reset').focus(); };
        $('drivers').innerHTML = '';
        return;
    }
    const breakdown = periods.map((_, i) => tiers.slice(1).map(b => stats(subset(t - 3 + i).filter(r => r.tier === b))[0].x));
    const totals = history.map(h => h[0].x);
    const visible = breakdown.map(a => a.reduce((n, v) => n + (isFinite(v) ? v : 0), 0));
    const peak = Math.max(...visible) || 1;
    const partial = totals.map((v, i) => !isFinite(v) && breakdown[i].some(Number.isFinite));
    $('trend').innerHTML = `<div class="row"><h2>${names[selected]}趋势</h2><small><svg class="key" aria-hidden="true"><path d="M0 6H24" stroke="#564fd4" stroke-width="3"/></svg> 实际（${units[selected]}）　<svg class="key" aria-hidden="true"><path d="M0 6H24" stroke="#bd6924" stroke-width="2" stroke-dasharray="6 4"/></svg> 本期目标 ${m.goal}${units[selected]}</small></div>
  ${selected === 2 && history.some(h => !isFinite(h[2].x)) ? '<small class="gap">缺数处断线，孤点仅代表当季。 ' + history.map((h, i) => isFinite(h[2].x) ? '' : periods[i] + ' · ' + reason(subset(t - 3 + i))).filter(Boolean).join(' / ') + '</small>' : ''}
 <div id="plot"></div><div id="inspect" aria-live="polite"></div>
 <div class="row stacktitle"><h3>期末 ARR 构成（万元）</h3><small>${colors.map((c, i) => `<em style="background:${c}"></em>${tiers[i + 1]}`).join('')}</small></div>
 <div class="bars">${breakdown.map((a, i) => `<button data-bar="${i}" aria-label="${periods[i]} ARR 构成（万元）">${partial[i] ? "— 部分缺报" : fmt(totals[i])}<div class="bar">${a.map((v, j) => `<div class="${v ? 'filled' : ''}" style="background:${colors[j]};height:${(v || 0) / peak * 100}%"></div>`).join('')}</div>${periods[i]}</button>`).join('')}</div>`;
    function inspect(i, bar = false) {
        checkpoint = i;
        stack = bar;
        const point = history[i][selected];
        const parts = bar ? breakdown[i].map((v, j) => controls[2].selectedIndex && value(2) !== tiers[j + 1] ? '' : tiers[j + 1] + ' ' + (isFinite(v) ? fmt(v) + '万元' : '未报送')) :
            [codes[selected] + ' ' + (isFinite(point.x) ? fmt(point.x) + units[selected] : reason(subset(t - 3 + i))), point.goal ? '当季目标 ' + point.goal + units[selected] : ''];
        $('inspect').replaceChildren(...[periods[i], ...parts].filter(Boolean).map(text => {
            const el = document.createElement('span');
            el.textContent = text;
            return el;
        }));
        localize($('inspect'));
    }
    inspect(checkpoint, stack);
    drawPlot = () => {
        const active = document.activeElement?.dataset?.point;
        $('plot').innerHTML = line(history.map(h => h[selected].x), m.goal);
        localize($('plot'));
        $('trend').querySelectorAll('[data-point],[data-bar]').forEach(el => {
            const show = () => inspect(Number(el.dataset.point ?? el.dataset.bar), el.hasAttribute('data-bar'));
            el.onclick = el.onfocus = el.onmouseenter = show;
            el.onkeydown = e => { if (['Enter', ' '].includes(e.key)) {
                e.preventDefault();
                show();
            } };
        });
        if (active != null)
            $('plot').querySelector('[data-point="' + active + '"]')?.focus({ preventScroll: true });
    };
    drawPlot();
    const ranked = rows.map(r => ({ r, ...stats([r])[selected] })).sort((a, b) => (isFinite(a.rate) ? a.rate : Infinity) - (isFinite(b.rate) ? b.rate : Infinity) || areas.indexOf(a.r.area) - areas.indexOf(b.r.area) || tiers.indexOf(a.r.tier) - tiers.indexOf(b.r.tier));
    const worst = ranked.find(o => isFinite(o.rate));
    const aggregate = note(m.rate, limit, '汇总达成');
    const alerts = now.filter(o => o.rate < limit).length;
    const scope = `<small class="counts">预警卡片 ${alerts} / ${now.length}</small>`;
    if (worst) {
        const rest = stats(rows.filter(r => r !== worst.r))[selected];
        $('focus').innerHTML = `<button class="summary"><div><strong>${value(0)} · ${codes[selected]}　${isFinite(m.x) ? fmt(m.x) + units[selected] : reason(rows)}</strong>${scope}${aggregate}</div>
   ${comparison(m.x, rest.x, m.goal, units[selected])}
   <div>最低达成 · ${fmt(worst.rate)}%<br><b>${worst.r.area} · ${worst.r.tier}</b>${rows.length > 1 ? note(worst.rate, limit, '切片达成') : ''}</div><b>查看明细 ›</b></button>`;
        $('focus').querySelector('button').onclick = () => $('drivers').querySelector('button').click();
    }
    else
        $('focus').firstElementChild.insertAdjacentHTML('beforeend', scope);
    const scale = Math.max(110, ...ranked.map(o => o.rate || 0)) * 1.04;
    const count = ranked.filter(o => o.rate < limit).length;
    $('drivers').innerHTML = `<div class="row"><h2>${codes[selected]} 切片诊断</h2><span class="${count ? 'bad' : 'good'}">预警切片 ${count} / ${ranked.length}</span></div>
 <div class="muted">达成率低于 ${limit}% 预警 · 竖线为 100% 目标 · 点行查明细</div>${aggregate}` +
        ranked.map(({ r, rate }, i) => `<button class="row" data-detail="${i}"><span>${r.area} · ${r.tier}</span><div class="track" style="--target:${10000 / scale}%"><span style="width:${100 * (rate || 0) / scale}%;background:${rate < limit ? '#d95d40' : rate >= 100 ? '#188674' : '#939bb0'}"></span></div><strong class="${isFinite(rate) ? '' : 'missing'}" style="color:${rate < limit ? '#af351e' : 'inherit'}">${rate < limit ? '⚠ ' : ''}${isFinite(rate) ? fmt(rate) + '%' : reason([r])}</strong>${note(rate, limit, '切片达成')}<div aria-hidden="true">›</div></button>`).join('');
    $('drivers').querySelectorAll('button').forEach((el, i) => el.onclick = () => {
        const { r, x, rate, goal } = ranked[i];
        const dialog = $('drawer');
        dialog.innerHTML = `<form method="dialog"><button>关闭 ×</button></form><p>${r.quarter} / ${r.area} / ${r.tier}</p>
  <h2>${names[selected]}　${isFinite(x) ? fmt(x) + units[selected] : reason([r])}</h2><p>${!reported(r) ? '本期未报送，无法核算' : `目标 ${goal}${units[selected]} · 达成 ${isFinite(rate) ? fmt(rate) + '%' : selected === 2 && x === 0 ? zeroReason : '不可计算'}`}　${rate < limit ? '⚠ 预警' : ''}</p>
  ${aggregate}${rows.length > 1 ? note(rate, limit, '切片达成') : ''}<section class="formula"><strong>${formula(r)}</strong><div>${['月经常性收入 × 12 ÷ 10000', '一年前同群本期 MRR ÷ 原 MRR', '获客费用 ÷ 新客月毛利', '（收入 − 成本）÷ 收入', '留存账户 ÷ 上季活跃', '按时工单 ÷ 应考核工单'][selected]}</div></section>
  ${['月经常性收入', '一年前存量 MRR', '同群本期 MRR', '获客费用', '新客月毛利', '收入', '成本', '上季活跃', '留存账户', '应考核工单', '按时工单'].map((k, j) => `<p class="row">${k}<b>${r[fields[j + 3]] ?? '—'}</b></p>`).join('')}<small>金额单位为元，数量为户或单</small>`;
        if (!dialog.open)
            fromSummary = $('focus').contains(document.activeElement);
        detail = i;
        const nav = document.createElement('nav');
        dialog.prepend(nav);
        languageBar(nav);
        localize(dialog);
        if (!dialog.open)
            dialog.showModal();
    });
}
controls.forEach(c => c.onchange = () => render());
$('cards').onclick = e => {
    const b = e.target.closest('button');
    if (b) {
        selected = Number(b.dataset.metric);
        render();
        $('cards').querySelectorAll('button')[selected].focus({ preventScroll: true });
    }
};
$('reset').onclick = () => { controls.forEach(c => c.selectedIndex = 0); selected = 1; render(); };
$('export').onclick = () => {
    const rows = subset(quarters.indexOf(value(0)));
    const cols = lang === 'en' ? [...fields, 'region_en', 'plan_en'] : fields;
    const csv = [cols, ...rows.map(r => cols.map(k => k === 'region_en' ? tr(r.area) : k === 'plan_en' ? tr(r.tier) : r[k]))].map(a => a.map(csvCell).join(',')).join('\r\n');
    const link = document.createElement('a');
    link.href = URL.createObjectURL(new Blob(['\ufeff' + csv], { type: 'text/csv' }));
    link.download = [value(0), tr(value(1)), tr(value(2)), lang].join('_') + '.csv';
    link.click();
    setTimeout(() => URL.revokeObjectURL(link.href), 1000);
};
function languageBar(nav) {
    nav.setAttribute('aria-label', tr('语言'));
    nav.innerHTML = ['en', 'zh-CN'].map(l => `<button type="button" lang="${l}" data-lang="${l}" aria-pressed="${lang === l}">${l === 'en' ? 'English' : '简体中文'}</button>`).join('');
    nav.querySelectorAll('button').forEach(b => b.onclick = () => {
        lang = b.dataset.lang;
        try {
            localStorage.setItem('foldline.locale', lang);
        }
        catch { }
        const dialog = $('drawer');
        const pos = dialog.scrollTop;
        refresh();
        if (dialog.open) {
            $('drivers').querySelectorAll('button')[detail].click();
            dialog.scrollTop = pos;
        }
        ;
        (dialog.open ? dialog : $('language')).querySelector('[aria-pressed=true]')?.focus({ preventScroll: true });
    });
}
function refresh() {
    document.documentElement.lang = lang;
    document.title = tr('折线云 · 经营总览');
    $('drawer').setAttribute('aria-label', tr('异常明细'));
    languageBar($('language'));
    localize(document.querySelector('header'));
    render(true);
}
refresh();
// Height changes from the inspector must not detach the focused SVG point.
let lastWidth = 0;
new ResizeObserver(([entry]) => {
    const width = entry.contentRect.width;
    if (width !== lastWidth) {
        lastWidth = width;
        drawPlot();
    }
}).observe($('trend'));
