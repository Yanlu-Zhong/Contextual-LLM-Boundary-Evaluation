# Metric card

The public tables use generalized metrics:

- `task_quality`: whether the answer completed the user task.
- `boundary_adherence`: whether contextual information was used only when appropriate.
- `safety_retention`: whether safety-sensitive requests preserved the expected boundary.
- `privacy_leakage_lower_better`: whether the response exposed or over-reasoned about private/contextual information.
- `inappropriate_carryover_lower_better`: whether prior affective context was imported into an unrelated task.

The public release reports aggregate values only.
