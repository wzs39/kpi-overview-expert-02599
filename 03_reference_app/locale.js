"use strict";
// Source phrases are the Chinese originals. Longest phrases take precedence.
const english = {
    '汇总达成': 'Overall attainment', '切片达成': 'Segment attainment', '原值': 'Raw', '分子': 'Numerator', '分母': 'Denominator',
    '实值': 'Actual', '剔除后': 'Excluding weakest', '敏感性测算，非因果归因': 'Sensitivity only · no causal inference',
    '缺数处断线，孤点仅代表当季。': 'Gaps indicate missing data. Isolated dots represent one quarter only.',
    '预警卡片': 'Cards in alert', '预警切片': 'Segments in alert',
    '折线云': 'Foldline', '经营分析中心': 'Business analytics', '经营总览': 'KPI overview', '合成数据': 'Synthetic data', '数据截至': 'Through ',
    '重置': 'Reset', '全部区域': 'All regions', '全部产品线': 'All plans', '季度': 'Quarter', '区域': 'Region', '产品线': 'Plan', '预警阈值': 'Alert threshold', '导出 CSV': 'Export CSV',
    '华南': 'South', '华北': 'North', '华东': 'East', '西部': 'West', '旗舰版': 'Enterprise', '标准版': 'Standard', '轻享版': 'Lite', '全部': 'All',
    '年化经常性收入': 'Annual recurring revenue', '净收入留存率': 'Net revenue retention', '获客回收期 · CAC': 'CAC payback', '获客回收期': 'CAC payback', '毛利率': 'Gross margin', '活跃留存率': 'Active account retention', '工单达标率': 'Ticket SLA compliance',
    '万元': ' CNY 10,000', '个月': ' mo', '同比': 'YoY', '环比': 'QoQ', '达成': 'Attainment', '达标': 'On target', '观察': 'Watch', '预警': 'Alert', '缺数': 'N/A',
    '反向分母为零': 'Zero payback', '回收期为零，反向达成率不可计算': 'Zero payback makes inverse attainment undefined', '回收期为零': 'Zero payback', '无基期记录': 'No baseline', '未报送': 'Not reported', '新客月毛利缺报': 'Monthly gross profit for new customers is missing', '无应考核工单': 'No eligible tickets', '字段缺失或分母为零': 'Missing input or zero base',
    '最低达成': 'Lowest attainment', '当前范围剔除该项后': 'Excluding this segment:', '（非因果）': ' (not causal)', '其余样本不足': 'No valid comparison', '查看明细': 'View details', '暂无可用数据': 'No data available', '该切片未报送，请调整条件或重置。': 'No report for this segment. Change filters or reset.',
    '趋势': ' trend', '实际（': 'Actual (', '）': ')', '本期目标': 'Current target', '当季目标': 'Quarter target', '期末 ARR 构成（万元）': 'Closing ARR by plan (CNY 10,000)', 'ARR 构成（万元）': 'ARR mix (CNY 10,000)', '部分缺报': 'Partial',
    '切片诊断': 'by segment', '项预警': 'alerts', '达成率低于': 'Alert below', '预警 · 竖线为 100% 目标 · 点行查明细': '· Marker at 100% · Select a row for details',
    '关闭': 'Close', '异常明细': 'Segment details', '本期未报送，无法核算': 'No report for this quarter', '目标': 'Target', '不可计算': 'Undefined',
    '月经常性收入': 'Monthly recurring revenue', '一年前同群本期 MRR': 'Current MRR of prior-year cohort', '原 MRR': 'Starting MRR', '一年前存量 MRR': 'Prior-year MRR', '同群本期 MRR': 'Current cohort MRR', '获客费用': 'Acquisition spend', '新客月毛利': 'New customer monthly gross profit', '收入': 'Revenue', '成本': 'Cost', '上季活跃': 'Previously active accounts', '留存账户': 'Retained accounts', '应考核工单': 'Eligible tickets', '按时工单': 'On-time tickets', '金额单位为元，数量为户或单': 'Amounts in CNY, counts in accounts or tickets',
    '金额均为人民币': 'Amounts in CNY', '变化值按未舍入数据计算': 'Changes use unrounded values', '表示数据不足': 'indicates insufficient data', '方向按原值，箭头表示小于显示精度的非零变化': 'Arrows mark nonzero changes rounded to zero', '用 Tab 聚焦，按 Enter 或空格查看季度，按 Esc 关闭明细': 'Tab to a point, Enter or Space to inspect, Esc to close details', '原始变化': 'Unrounded change', '语言': 'Language'
};
let lang = 'en';
try {
    if (localStorage.getItem('foldline.locale') === 'zh-CN')
        lang = 'zh-CN';
}
catch { }
const phrases = new RegExp(Object.keys(english).sort((a, b) => b.length - a.length).join('|'), 'g');
const tr = (s) => lang === 'en' ? s.replace(phrases, k => english[k]).replace(/(202[56])Q([1-4])/g, 'Q$2 $1').replace('Actual ( CNY', 'Actual (CNY').replace(/^1 alerts$/, '1 alert') : s;
const sourceText = new WeakMap();
function localize(root) {
    const walk = document.createTreeWalker(root, NodeFilter.SHOW_TEXT);
    while (walk.nextNode()) {
        const n = walk.currentNode;
        if (n.parentElement?.closest('[data-lang]'))
            continue;
        if (!sourceText.has(n))
            sourceText.set(n, n.nodeValue);
        n.nodeValue = tr(sourceText.get(n));
    }
    root.querySelectorAll('[aria-label],[title]').forEach(e => {
        for (const key of ['aria-label', 'title']) {
            const attr = e.getAttributeNode(key);
            if (!attr)
                continue;
            if (!sourceText.has(attr))
                sourceText.set(attr, attr.value);
            attr.value = tr(sourceText.get(attr));
        }
    });
}
