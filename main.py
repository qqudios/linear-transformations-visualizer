from input import get_user_matrix, choose_mode, get_vector
from math_core import generate_points, get_matrix, transform_points
from visualization.plotter import draw_points
import numpy as np

def main():
    mode = choose_mode()

    if mode == "matrix":
        A = get_user_matrix()
        print(f"\n{A}\n")
    else:
        print("Enter the first vector:")
        e1 = get_vector()
        print("Enter the second vector:")
        e2 = get_vector()
        E = np.column_stack([e1, e2])

        print("\nNow enter transformed vectors")
        print("\nThe first transformed vector:")
        n1 = get_vector()
        print("The second transformed vector:")
        n2 = get_vector()
        N = np.column_stack([n1, n2])

        print("\nMatrix as a linear transformation: ")
        A = get_matrix(E, N)
        print(f"\n{A}\n")

    points = generate_points()
    new_points = transform_points(A, points)

    draw_points(points, new_points)

if __name__ == "__main__":
    main()