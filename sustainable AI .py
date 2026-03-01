import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
days = np.array(range(1, 31)).reshape(-1, 1)
energy = np.array([
12,13,11,14,15,13,12,
16,18,17,15,14,19,20,
21,22,20,19,18,23,24,
22,21,25,26,24,23,27,28,29
])
model = LinearRegression()
model.fit(days, energy)
future = np.array(range(31, 38)).reshape(-1, 1)
prediction = model.predict(future)

print("Predicted Energy Usage:")
for i in range(7):
    carbon = prediction[i] * 0.85
    print(f"Day {31+i}: {prediction[i]:.2f} kWh | CO2: {carbon:.2f} kg")
plt.plot(days, energy)
plt.plot(future, prediction)
plt.xlabel("Days")
plt.ylabel("Energy (kWh)")
plt.title("EcoPulse Energy Prediction")
plt.show()
