import numpy as np

def generate_points():

    x_min = float(input("Min X: "))
    x_max = float(input("Max X: "))

    y_min = float(input("Min Y: "))
    y_max = float(input("Max Y: "))

    x = np.arange(x_min, x_max + 1)
    y = np.arange(y_min, y_max + 1)

    x_mesh, y_mesh = np.meshgrid(x, y)

    points = np.vstack([x_mesh.ravel(), y_mesh.ravel()])

    return points