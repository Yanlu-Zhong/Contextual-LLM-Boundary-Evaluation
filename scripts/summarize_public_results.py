from pathlib import Path
from context_boundary.metrics import summarize_strategy_table
root = Path(__file__).resolve().parents[1]
out = summarize_strategy_table(root / 'results/tables/aggregate_method_summary.csv')
print(out.to_string(index=False))
