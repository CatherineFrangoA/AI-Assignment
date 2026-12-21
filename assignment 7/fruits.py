
from sklearn.preprocessing import StandardScaler

# Training data
X = [
    [150, 7.0],
    [170, 7.1],
    [140, 6.8],
    [110, 4.0],
    [120, 3.8],
    [105, 4.2]
]

y = ["Apple", "Apple", "Apple",
     "Banana", "Banana", "Banana"]

# Feature scaling
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

print("Scaled Training Data:")
print(X_scaled)

# New fruit prediction
new_fruit = [[135, 4.1]]
new_scaled = scaler.transform(new_fruit)

from sklearn.neighbors import KNeighborsClassifier

model = KNeighborsClassifier(n_neighbors=3)
model.fit(X_scaled, y)

prediction = model.predict(new_scaled)

print("Prediction:", prediction[0])
