import json
import matplotlib.pyplot as plt
from collections import defaultdict
import numpy as np
from scipy.interpolate import griddata
from mpl_toolkits.mplot3d import Axes3D

with open("results.json", "r") as f:
    data = json.load(f)

solver_data = defaultdict(lambda: defaultdict(list))

for instance_name, instance in data.items():
    n = instance["n"]
    num_edges = instance["num_edges"]

    for result in instance["results"]:
        solver = result["solver"]
        runtime = result["runtime"]
        solver_data[solver][(n, num_edges)].append(runtime)

for solver, point_dict in solver_data.items():
    xs = []
    ys = []
    zs = []

    for (n, num_edges), runtimes in point_dict.items():
        xs.append(n)
        ys.append(num_edges)
        zs.append(np.mean(runtimes))

    xs = np.array(xs)
    ys = np.array(ys)
    zs = np.array(zs)

    if len(xs) < 3:
        print(f"Skipping {solver}: not enough points.")
        continue

    xi = np.linspace(xs.min(), xs.max(), 50)
    yi = np.linspace(ys.min(), ys.max(), 50)
    X, Y = np.meshgrid(xi, yi)
    Z = griddata((xs, ys), zs, (X, Y), method='linear')

    fig = plt.figure(figsize=(10, 7))
    ax = fig.add_subplot(111, projection='3d')

    ax.plot_surface(X, Y, Z, alpha=0.8)
    ax.scatter(xs, ys, zs, s=40)

    ax.set_xlabel("Number of vertices (n)")
    ax.set_ylabel("Number of edges")
    ax.set_zlabel("Average runtime (s)")
    ax.set_title(f"{solver}: Interpolated Runtime Surface")

    plt.show()