import numpy as np
import tensorflow as tf
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

iris = load_iris()
X = iris.data
y = iris.target

# separa treino/teste mantendo a proporcao das classes
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

# padroniza as medidas (media 0, desvio 1)
scaler = StandardScaler()
X_train = scaler.fit_transform(X_train)
X_test = scaler.transform(X_test)

model = tf.keras.Sequential([
    tf.keras.Input(shape=(4,)),
    tf.keras.layers.Dense(10, activation="relu"),
    tf.keras.layers.Dense(10, activation="relu"),
    tf.keras.layers.Dense(3, activation="softmax"),
])

model.compile(
    optimizer="adam",
    loss="sparse_categorical_crossentropy",
    metrics=["accuracy"],
)

model.fit(X_train, y_train, epochs=100, validation_split=0.1, verbose=0)

loss, accuracy = model.evaluate(X_test, y_test, verbose=0)
print(f"Acuracia no conjunto de teste: {accuracy:.2%}")

predictions = model.predict(X_test, verbose=0)
predicted_classes = np.argmax(predictions, axis=1)

for real, previsto in zip(y_test[:10], predicted_classes[:10]):
    especie_real = iris.target_names[real]
    especie_prevista = iris.target_names[previsto]
    print(f"Real: {especie_real} - Previsto: {especie_prevista}")
