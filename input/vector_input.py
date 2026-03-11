import numpy as np

def get_vector():

    e = np.zeros(2)

    for i in range(2):
        
        value = input()

        try:
            e[i] = float(value)
        except:
            print("Invalid number. Setting value to 0.")
            e[i] = value

    return e