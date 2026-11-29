"""Dependency-free evaluation primitives."""
from math import isfinite
from random import Random


def iou(a, b):
    """Intersection over union for finite, positive-area xyxy boxes."""
    for box in (a, b):
        if len(box) != 4 or not all(map(isfinite, box)):
            raise ValueError("Expected four finite coordinates")
        if box[2] <= box[0] or box[3] <= box[1]:
            raise ValueError("Expected positive box area")
    overlap = max(0, min(a[2], b[2]) - max(a[0], b[0]))
    overlap *= max(0, min(a[3], b[3]) - max(a[1], b[1]))
    area = lambda x: (x[2] - x[0]) * (x[3] - x[1])
    return overlap / (area(a) + area(b) - overlap)


def metrics(tp, fp, fn, frames):
    """Counts relative to reference labels; undefined ratios return None."""
    if any(type(x) is not int or x < 0 for x in (tp, fp, fn, frames)):
        raise ValueError("Expected nonnegative integer counts")
    def ratio(a, b):
        return a / b if b else None
    return dict(precision=ratio(tp, tp + fp), recall=ratio(tp, tp + fn),
                f1=ratio(2 * tp, 2 * tp + fp + fn),
                fp_per_frame=ratio(fp, frames))


def group_split(groups, *, seed=0, validation=0.2, test=0.2):
    """Return row indices; fractions refer to unique groups, not rows."""
    if not (0 < validation < 1 and 0 < test < 1 and validation + test < 1):
        raise ValueError("Invalid fractions")
    groups = list(groups)
    unique = list(dict.fromkeys(groups))
    Random(seed).shuffle(unique)
    nv, nt = round(len(unique) * validation), round(len(unique) * test)
    if min(nv, nt, len(unique) - nv - nt) < 1:
        raise ValueError("Insufficient groups for nonempty splits")
    val, tst = set(unique[:nv]), set(unique[nv:nv + nt])
    result = {"train": [], "val": [], "test": []}
    for index, group in enumerate(groups):
        result["val" if group in val else "test" if group in tst else "train"].append(index)
    return result


def average_precision(tp, fp, positives):
    """Interpolated AP from score-ordered threshold increments."""
    tp, fp = list(tp), list(fp)
    if type(positives) is not int or positives <= 0:
        raise ValueError("Expected positive reference count")
    if len(tp) != len(fp) or any(type(x) is not int or x < 0 for x in tp + fp):
        raise ValueError("Invalid detection counts")
    if sum(tp) > positives:
        raise ValueError("Too many true positives")
    recall, precision = [0.0], [0.0]
    t = f = 0
    for dt, df in zip(tp, fp):
        t += dt
        f += df
        recall.append(t / positives)
        precision.append(t / (t + f) if t + f else 0.0)
    recall.append(1.0)
    precision.append(0.0)
    for i in range(len(precision) - 2, -1, -1):
        precision[i] = max(precision[i], precision[i + 1])
    return sum((recall[i] - recall[i - 1]) * precision[i]
               for i in range(1, len(recall)))
