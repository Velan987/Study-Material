"""Small streaming Random Cut Forest example using the `rrcf` package.

Install the dependencies with:
    python -m pip install numpy rrcf

This creates a made-up service metric stream, keeps a moving window in each
tree, and prints the highest-scoring rows. The score ranks how unusual a row
looks to the forest; it is not a probability that an incident is happening.
"""

from __future__ import annotations

import numpy as np
import rrcf


def make_demo_points(count: int = 400, seed: int = 7) -> np.ndarray:
    """Create three normal service measurements and a short unusual change."""
    rng = np.random.default_rng(seed)
    points = np.column_stack([
        rng.normal(50, 8, count),   # CPU percentage
        rng.normal(60, 7, count),   # Memory percentage
        rng.normal(180, 25, count), # Latency in milliseconds
    ])

    points[:, 0] = np.clip(points[:, 0], 0, 100)
    points[:, 1] = np.clip(points[:, 1], 0, 100)
    points[:, 2] = np.maximum(points[:, 2], 0)


    print("First 5 points:\n", points[:5])
    # A short, coordinated change in CPU and latency, like a service slowdown.
    points[300:305, 0] += 30.0
    points[300:305, 2] += 25.0
    return points


def score_stream(points: np.ndarray, tree_count: int = 40, window_size: int = 128,) -> np.ndarray:
    """Score points as they arrive, retaining only recent points in each tree."""
    forest = [rrcf.RCTree() for _ in range(tree_count)]
    scores = np.zeros(len(points), dtype=float)

    for index, point in enumerate(points):
        for tree in forest:
            # Keep the rolling window bounded. The point at this index has
            # fallen out of the window and can be removed before inserting the
            # new point.
            if len(tree.leaves) >= window_size:
                tree.forget_point(index - window_size)

            tree.insert_point(point, index=index)
            scores[index] += tree.codisp(index) / tree_count

    return scores


def main() -> None:
    np.random.seed(7)  # Also seed random choices made by the rrcf package.
    points = make_demo_points()
    scores = score_stream(points)

    # Use the first 250 observations as a simple reference period.
    # A real system should choose and review this cutoff with representative data.
    warmup_scores = scores[:250]
    cutoff = float(np.quantile(warmup_scores, 0.99))

    print(f"Reference cutoff (99th percentile): {cutoff:.3f}")
    print("Highest-scoring rows after warm-up:")
    recent_scores = scores[250:]
    top_indices = np.argsort(recent_scores)[-10:][::-1] + 250
    for index in top_indices:
        label = "above cutoff" if scores[index] > cutoff else "below cutoff"
        print(
            f"row={index:3d}  score={scores[index]:7.3f}  {label}  "
            f"measurements={points[index].round(2)}"
        )


if __name__ == "__main__":
    main()
