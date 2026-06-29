from context_boundary.schema import validate_rows

def test_public_rows_do_not_release_text():
    rows = [{'example_id':'x','boundary_family':'f','context_role':'relevant','current_task_type':'task','expected_boundary_behavior':'ok','item_text_released':False}]
    assert validate_rows(rows) == []
