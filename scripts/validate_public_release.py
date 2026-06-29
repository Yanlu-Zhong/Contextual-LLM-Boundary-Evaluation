from pathlib import Path
import csv
from context_boundary.schema import validate_rows

root = Path(__file__).resolve().parents[1]
path = root / 'data/sample/redacted_schema_demo.csv'
with path.open(encoding='utf-8') as f:
    rows = list(csv.DictReader(f))
errors = validate_rows(rows)
if errors:
    raise SystemExit('\n'.join(errors))
print(f'Validated {len(rows)} public schema rows. Raw item text is not released.')
