import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score

# Read the CSV file into a pandas DataFrame
data = pd.read_csv('witcher_data.csv')

# Drop the 'oils' column
data.drop('oils', axis=1, inplace=True)

# Convert categorical data using one-hot encoding
data = pd.get_dummies(data, columns=['monster_class', 'monster_susceptibility', 'fight'])
# Sort the columns of the training data
data = data.reindex(sorted(data.columns), axis=1)

# Define target variable
target = data['fight_yes']
data.drop(['fight_yes', 'fight_no'], axis=1, inplace=True)

# Split the data into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(data, target, test_size=0.2, random_state=42)

# Initialize the decision tree classifier
clf = DecisionTreeClassifier()

# Train the classifier on the training data
clf.fit(X_train, y_train)

# Make predictions on the testing data
y_pred = clf.predict(X_test)
print(y_pred)
# Calculate the accuracy of the model
accuracy = accuracy_score(y_test, y_pred)
print("Accuracy:", accuracy)


import matplotlib.pyplot as plt
from sklearn.tree import plot_tree

#Change the size here
plt.figure(figsize=(30,20))
plot_tree(clf, feature_names=data.columns, class_names=["No", "Yes"], filled=True)
plt.show()

def preprocess_input(input_data, desired_class, data):
    # Convert categorical data using one-hot encoding
    input_data_processed = pd.get_dummies(data, columns=['monster_class', 'monster_susceptibility'])
    
    # Ensure that all columns from the training data are present in the input data
    # If some categories are missing in the input data, add dummy columns with zeros
    missing_columns = set(input_data_processed.columns) - set(input_data.columns)
    for column in missing_columns:
        input_data[column] = 0
    
    # Add the desired monster class column
    input_data['monster_class_' + desired_class] = 1
    
    return input_data


def predict_attack(input_data):
    # Preprocess the input data
    # input_data_processed = preprocess_input(input_data)
    # Make prediction

    if 'fight' in input_data:
        input_data.drop('fight', axis=1, inplace=True)

    # Sort the columns to match the order during training
    input_data = input_data.reindex(sorted(input_data.columns), axis=1)

    prediction = clf.predict(input_data)
    return prediction


'''import pandas as pd
import sys
import graphviz
from c_45 import C45Classifier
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

file = 'rules.txt'
model.rules_to_file(file)


# Generate the decision tree diagram
#model.generate_tree_diagram(graphviz, "tree.png")
'''

