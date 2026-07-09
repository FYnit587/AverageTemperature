import matplotlib.pyplot as plt
import japanize_matplotlib
import numpy as np

temp = list()
months = list()

temp = [23.6, 23.7, 23.8, 24.4, 23.8]

for i in range(2021, 2026):
    months.append("%d年"%i)

plt.plot(months, temp, marker= 'o')
plt.title("過去５年分の沖縄県の平均気温")
plt.xlabel('年'); plt.ylabel('気温[℃]')
#plt.axis(xmin = -0.5, xmax=11.5, ymin = 0, ymax = 35)
plt.grid()

plt.savefig("temp.svg")
plt.show()

