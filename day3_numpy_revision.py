import numpy as np

def calculate_vectors(r, v):

    magnitude_r = np.linalg.norm(r)

    magnitude_v = np.linalg.norm(v)

    h = np.cross(r, v)

    return magnitude_r, magnitude_v, h


# Example
r = np.array([3, 4, 5])
v = np.array([1, 2, 3])

result = calculate_vectors(r, v)

print("Magnitude of r:", result[0])
print("Magnitude of v:", result[1])
print("Specific angular momentum:", result[2])