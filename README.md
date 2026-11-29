# lib-ml

Experimental Python 3.11+ library for model evaluation and group-aware data splitting. Author: Mateusz Pomianek. Apache-2.0.

```bash
python -m pip install .
python -m unittest discover -s tests -v
```

```python
from lib_ml import iou, metrics, average_precision, group_split
print(metrics(3, 1, 1, 10))
```

AP uses all-points interpolation; aggregate tied scores before calling. Group split fractions refer to groups, not rows. Undefined count ratios return None. No training backend or published release yet.
