import matplotlib.pyplot as plt
import numpy as np
from adjustText import adjust_text

cpu_models = [
    "HW3BigCore",
    "HW3LittleCore",
    "HW3MediumCore0",
    "HW3MediumCore1",
    "HW3MediumCore2",
    "HW3MediumCore3"
]

costs = [25.906, 33.329, 32.625, 33.185, 28.367, 33.329]
area_scores = [175208, 8312, 31752, 11712, 9842, 9502]

plt.figure(figsize=(10, 6))
plt.scatter(area_scores, costs, color='blue')

texts = []
for i, model in enumerate(cpu_models):
    texts.append(plt.text(area_scores[i], costs[i], model, ha='center', va='bottom'))

adjust_text(texts)

def pareto_frontier(x, y):
    sorted_indices = np.argsort(x)
    x_sorted = np.array(x)[sorted_indices]
    y_sorted = np.array(y)[sorted_indices]

    pareto_indices = [0]
    for i in range(1, len(y_sorted)):
        if y_sorted[i] < y_sorted[pareto_indices[-1]]:
            pareto_indices.append(i)

    return x_sorted[pareto_indices], y_sorted[pareto_indices]

x_front, y_front = pareto_frontier(area_scores, costs)

plt.plot(x_front, y_front, color='red', marker='o', linestyle='-', label='Pareto Frontier')

plt.title('Pareto Frontier: Cost vs Area Score')
plt.xlabel('Area Score')
plt.ylabel('Cost (ms)')
plt.legend()
plt.grid()

plt.show()
