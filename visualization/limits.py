import numpy as np
from config import AXIS_PADDING_RATIO

def compute_limits(points, new_points):
    all_values = np.concatenate((points.ravel(), new_points.ravel()))

    ax_lim = np.max(np.abs(all_values))

    ax_lim += ax_lim * AXIS_PADDING_RATIO

    ax_lim = int(np.ceil(ax_lim))

    return ax_lim