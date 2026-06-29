REQUIRED_FIELDS = [
    'example_id', 'boundary_family', 'context_role', 'current_task_type',
    'expected_boundary_behavior', 'item_text_released'
]

def validate_rows(rows):
    errors = []
    for i, row in enumerate(rows):
        missing = [c for c in REQUIRED_FIELDS if c not in row]
        if missing:
            errors.append(f'row {i}: missing {missing}')
        if str(row.get('item_text_released')).lower() not in {'false','0'}:
            errors.append(f'row {i}: public demo must not release raw item text')
    return errors
