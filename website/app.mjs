import { snapshot } from './engine.mjs';
const $ = id => document.getElementById(id);
let study, current, mask = 63, timer = null, target = 6, undo = '', opened = false;
const pct = n => `${(100 * n).toFixed(2)}%`;
const selected = name => document.querySelector(`input[name="${name}"]:checked`).value;
const stop = () => { clearInterval(timer); timer = null; $('play').textContent = 'Play rollout'; };
function applyStrategy() {
  const k = +$('budget').value, strategy = $('strategy').value;
  if (strategy === 'maximum' || strategy === 'minimum') mask = current.budgets[k][`${strategy}_mask`];
  else if (strategy !== 'custom') mask = current.orders[strategy].slice(0, k).reduce((m, j) => m | 1 << j, 0);
}
function conditionChanged() {
  stop();
  current = study.conditions.find(r => r.market === selected('market') && r.model === selected('model') && r.scenario === selected('scenario'));
  if ($('strategy').value === 'custom') $('strategy').value = 'sales';
  applyStrategy(); render(true);
}
function chart(plan) {
  const x = k => 55 + k * 50;
  const max = Math.ceil(Math.max(current.full_market, current.table[4095]) * 10 + 1) / 10;
  const y = v => 270 - 220 * v / max;
  let markup = '';
  for (let j = 0; j <= 4; j++) {
    const v = max * j / 4;
    markup += `<path class="grid" d="M55 ${y(v)}H655"/><text x="3" y="${y(v) + 5}">${(100 * v).toFixed(0)}%</text>`;
  }
  const rows = current.budgets;
  const area = rows.map(r => `${x(r.budget)},${y(r.maximum)}`).concat([...rows].reverse().map(r => `${x(r.budget)},${y(r.minimum)}`)).join(' ');
  markup += `<polygon class="area" points="${area}"/><path class="reference" d="M55 ${y(current.full_market)}H655"/>`;
  const strategy = $('strategy').value;
  if (['greedy', 'sales', 'standalone', 'hash'].includes(strategy)) markup += `<polyline class="policy" points="${rows.map(r => `${x(r.budget)},${y(r.policies[strategy].share)}`).join(' ')}"/>`;
  for (let k = 0; k <= 12; k += 2) markup += `<text text-anchor="middle" x="${x(k)}" y="296">${k}</text>`;
  markup += `<text text-anchor="middle" x="355" y="327">NAMEPLATE LAUNCHES</text><circle class="marker" cx="${x(plan.launches)}" cy="${y(plan.simulated_bev_choice_share)}" r="7"/>`;
  $('frontier').innerHTML = `<title id="frontier-title">Availability frontier</title><desc id="frontier-desc">${plan.launches} launches give ${pct(plan.simulated_bev_choice_share)} simulated BEV share. Same-budget range ${pct(plan.same_budget_minimum)} to ${pct(plan.same_budget_maximum)}. Full market reference ${pct(current.full_market)}.</desc>${markup}`;
}
function render(announce = false) {
  const plan = snapshot(current, mask);
  $('budget').value = plan.launches; $('budget-number').value = plan.launches;
  $('nameplates').replaceChildren(...current.groups.map((g, j) => {
    const label = document.createElement('label'); label.className = 'launch';
    const check = document.createElement('input'); check.type = 'checkbox'; check.checked = !!((mask >> j) & 1); check.setAttribute('aria-label', `Offer ${g.name}`);
    const span = document.createElement('span'); span.textContent = g.name;
    const small = document.createElement('small'); small.textContent = `${g.trim_count} trim counterparts · ${Math.round(g.sales).toLocaleString()} prior sales`; span.append(small);
    check.addEventListener('change', () => { stop(); mask ^= 1 << j; $('strategy').value = 'custom'; render(true); $('nameplates').querySelectorAll('input')[j].focus(); });
    label.append(check, span); return label;
  }));
  $('pool-caption').textContent = `Selected by historical sales before choice calculations. These twelve cover ${pct(current.pool_original_sales_fraction)} of the original market’s sales.`;
  $('share').textContent = pct(plan.simulated_bev_choice_share);
  $('range-text').textContent = `${plan.launches} of 12 launches · same-budget range ${pct(plan.same_budget_minimum)}–${pct(plan.same_budget_maximum)}`;
  const r = current.budgets[plan.launches];
  $('comparison').textContent = `Standalone ranking: ${pct(r.policies.standalone.share)}. Greedy: ${pct(r.policies.greedy.share)}. Exact best: ${pct(r.maximum)}. All twelve in this pool: ${pct(current.table[4095])}. Every counterpart in the full market: ${pct(current.full_market)}.`;
  chart(plan);
  if (announce) $('announcement').textContent = `${current.market}, ${current.scenario}, ${current.model}. ${plan.launches} launches, simulated share ${pct(plan.simulated_bev_choice_share)}.`;
}
$('open').addEventListener('click', () => {
  opened = true; $('open').setAttribute('aria-expanded', 'true');
  if (study) { $('workspace').hidden = false; $('load-state').hidden = true; }
  $('planner').scrollIntoView(); $('planner').focus({ preventScroll: true });
});
document.querySelector('.skip').addEventListener('click', event => { event.preventDefault(); $('open').click(); });
$('theme').addEventListener('click', () => {
  const dark = document.documentElement.toggleAttribute('data-dark');
  $('theme').setAttribute('aria-pressed', String(dark)); $('theme').textContent = dark ? 'Light theme' : 'Dark theme';
});
for (const input of document.querySelectorAll('.conditions input')) input.addEventListener('change', conditionChanged);
$('budget').addEventListener('input', () => { stop(); if ($('strategy').value === 'custom') $('strategy').value = 'sales'; applyStrategy(); render(true); });
$('strategy').addEventListener('change', () => { stop(); applyStrategy(); render(true); });
$('clear-selection').addEventListener('click', () => { stop(); mask = 0; $('strategy').value = 'custom'; render(true); });
$('play').addEventListener('click', () => {
  if (timer) return stop();
  target = Math.max(1, +$('budget').value);
  if ($('strategy').value === 'custom') $('strategy').value = 'sales';
  if (matchMedia('(prefers-reduced-motion: reduce)').matches) { $('budget').value = target; applyStrategy(); render(true); return; }
  $('budget').value = 0; applyStrategy(); render(); $('play').textContent = 'Pause rollout';
  timer = setInterval(() => { $('budget').value = +$('budget').value + 1; applyStrategy(); render(true); if (+$('budget').value >= target) stop(); }, 650);
});
document.addEventListener('visibilitychange', () => { if (document.hidden) stop(); });
new IntersectionObserver(entries => { if (!entries[0].isIntersecting) stop(); }).observe($('planner'));
try { $('notes').value = localStorage.getItem('offerline-notes') || ''; } catch { $('note-status').textContent = 'Browser storage unavailable; export can still include your notes.'; }
$('save-notes').addEventListener('click', () => { try { localStorage.setItem('offerline-notes', $('notes').value); $('note-status').textContent = 'Saved in this browser.'; } catch { $('note-status').textContent = 'Could not save. Export your notes instead.'; } });
$('clear-notes').addEventListener('click', () => { undo = $('notes').value; $('notes').value = ''; $('undo-notes').disabled = false; try { localStorage.removeItem('offerline-notes'); } catch {} $('note-status').textContent = 'Cleared. Undo is available until reload.'; });
$('undo-notes').addEventListener('click', () => { $('notes').value = undo; $('undo-notes').disabled = true; $('note-status').textContent = 'Restored in the editor. Save to keep it.'; });
const evidence = () => ({ ...snapshot(current, mask, $('notes').value), first_results_sha256: study.first_results_sha256 });
$('export').addEventListener('click', () => { const a = document.createElement('a'); const url = URL.createObjectURL(new Blob([JSON.stringify(evidence(), null, 2) + '\n'], { type: 'application/json' })); a.href = url; a.download = `offerline-${current.id}-${mask}.json`; a.click(); setTimeout(() => URL.revokeObjectURL(url), 1000); });
$('inspect').addEventListener('click', () => { stop(); $('numbers-body').textContent = JSON.stringify(evidence(), null, 2); $('numbers').showModal(); });
$('close-numbers').addEventListener('click', () => $('numbers').close());
async function load() {
  $('retry').hidden = true; $('load-state').hidden = false; $('load-state').textContent = 'Loading the complete subset table…';
  try {
    const metaResponse = await fetch('index.json'); if (!metaResponse.ok) throw new Error(`Study index: HTTP ${metaResponse.status}`);
    const meta = await metaResponse.json();
    const response = await fetch('study.json.gz'); if (!response.ok) throw new Error(`Study data: HTTP ${response.status}`);
    const bytes = await response.arrayBuffer(); const hash = [...new Uint8Array(await crypto.subtle.digest('SHA-256', bytes))].map(x => x.toString(16).padStart(2, '0')).join('');
    if (hash !== meta.compressed_sha256) throw new Error('Study data does not match the published hash.');
    study = JSON.parse(await new Response(new Blob([bytes]).stream().pipeThrough(new DecompressionStream('gzip'))).text());
    study.first_results_sha256 = meta.first_results_sha256;
    if (study.conditions.length !== 8 || study.conditions.some(r => r.table.length !== 4096)) throw new Error('Study table is incomplete.');
    conditionChanged(); $('load-state').textContent = 'All eight conditions loaded. Open the offering planner to explore.';
    if (opened) { $('workspace').hidden = false; $('load-state').hidden = true; }
  } catch (error) { study = null; $('workspace').hidden = true; $('load-state').textContent = `Study data could not load. ${error.message} The source and scope remain below.`; $('retry').hidden = false; }
}
$('retry').addEventListener('click', load);
load();
