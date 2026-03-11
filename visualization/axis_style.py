from matplotlib.ticker import MaxNLocator
from config import GRID_ALPHA

def style_axis(ax, ax_lim):

    ax.set_xlim(-ax_lim, ax_lim)
    ax.set_ylim(-ax_lim, ax_lim)

    ax.grid(True, alpha=GRID_ALPHA)

    ax.xaxis.set_major_locator(MaxNLocator(nbins=10))
    ax.yaxis.set_major_locator(MaxNLocator(nbins=10))

    ax.set_aspect("equal")

    ax.spines["left"].set_position("zero")
    ax.spines["bottom"].set_position("zero")

    ax.spines["right"].set_color("none")
    ax.spines["top"].set_color("none")