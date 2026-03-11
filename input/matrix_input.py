import numpy as np

def get_user_matrix():
    print("\nNow input the values for 2x2 transformation matrix")

    M = np.zeros((2, 2))

    for i in range(M.shape[0]):
        
        print(f"\nFill the row number {i+1}: ")

        for j in range(M.shape[1]):

            value = input(f"M[{i}, {j}]: ")

            try:
                M[i, j] = float(value)
            except:
                print("Invalid number. Setting value to 0.")
                M[i, j] = 0
                
    return M