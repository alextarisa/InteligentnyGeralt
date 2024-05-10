import pandas as pd
import graphviz
from C45 import C45Classifier
from sklearn.model_selection import train_test_split


# Load the dataset
data = pd.read_csv('witcher_data.csv')

# Split features and target variable
X = data.drop('fight', axis=1)
y = data['fight']

# Initialize and train the decision tree classifier
model = C45Classifier()
model.fit(X, y)

data_test = pd.read_csv('witcher_data.csv')
model.predict(X)
#model.predict(X,y)

# Evaluate the decision tree
model.evaluate(X, y)

model.summary()

# Generate the decision tree diagram
model.generate_tree_diagram(graphviz, "tree.png")
