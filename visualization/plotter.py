import matplotlib.pyplot as plt
from visualization.axis_style import style_axis
from visualization.limits import compute_limits
from config import FIGSIZE, POINT_SIZE, ORIGINAL_TITLE, TRANSFORMED_TITLE

def draw_points(points, new_points):

    fig = plt.figure
    fig, ((ax1, ax2)) = plt.subplots(
        nrows = 1,
        ncols = 2,
        figsize = FIGSIZE,
        sharey = True,
        sharex = True)
    
    ax1.scatter(points[0], points[1], s=POINT_SIZE)
    ax1.set_title(ORIGINAL_TITLE)
    ax2.scatter(new_points[0], new_points[1], s=POINT_SIZE)
    ax2.set_title(TRANSFORMED_TITLE)

    ax2.tick_params(labelleft=True)

    ax_lim = compute_limits(points, new_points)

    for ax in (ax1, ax2):
        style_axis(ax, ax_lim)

    plt.tight_layout()
    plt.show()
