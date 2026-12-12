export function snapshot(condition, mask, note = '') {
  if (!Number.isInteger(mask) || mask < 0 || mask > 4095) throw new Error('Choose a valid subset of the twelve nameplates.');
  const budget = mask.toString(2).replaceAll('0', '').length;
  const row = condition.budgets[budget];
  return {
    condition: condition.id,
    selected_mask: mask,
    launches: budget,
    selected_nameplates: condition.groups.filter((_, j) => (mask >> j) & 1).map(g => g.name),
    simulated_bev_choice_share: condition.table[mask],
    same_budget_minimum: row.minimum,
    same_budget_maximum: row.maximum,
    existing_offerings_share: condition.baseline,
    all_twelve_share: condition.table[4095],
    all_market_counterparts_share: condition.full_market,
    source_commit: '72b0e47620eac4ea8ada45c0bfa40cab7232cd45',
    source_input_sha256: '0ec0e7f10d10a44313a5068e46edcb6d4ff55523b75f3d527d9d3dfdf4c972b0',
    scope: 'Conditional fixed-model choice shares. Twelve historically sales-selected nameplates; all original offerings retained. No actual rollout, supply equilibrium, new survey or adoption forecast.',
    manual_note: note.trim() || null,
  };
}
