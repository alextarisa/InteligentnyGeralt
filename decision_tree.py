import pandas as pd
import numpy as np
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
X_train, X_test, y_train, y_test = train_test_split(data, target, test_size=0.1, random_state=42)

# Define sample weights based on the importance of 'witcher_level' and 'monster_level'
sample_weights = np.ones(len(X_train))  # Start with equal weights for all samples
witcher_level_weight = 2
monster_level_weight = 2

# Update weights for 'witcher_level' and 'monster_level' columns
witcher_level_index = X_train.columns.get_loc('witcher_level')
monster_level_index = X_train.columns.get_loc('monster_level')

sample_weights[X_train['witcher_level'] == 1] *= witcher_level_weight
sample_weights[X_train['monster_level'] == 1] *= monster_level_weight

# Initialize the decision tree classifier
clf = DecisionTreeClassifier()

# Train the classifier on the training data
clf.fit(X_train, y_train, sample_weight=sample_weights)

# Make predictions on the testing data
y_pred = clf.predict(X_test)

# Calculate the accuracy of the model
accuracy = accuracy_score(y_test, y_pred)
print("Decision tree accuracy:", accuracy)


import matplotlib.pyplot as plt
from sklearn.tree import plot_tree

#Change the size here
plt.figure(figsize=(50, 40))
plt.rcParams.update({'font.size': 60})
plot_tree(clf, feature_names=data.columns, class_names=["No", "Yes"], filled=True)
plt.savefig('tree_plot.png')  # Save the plot to a PNG file
plt.close()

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
    if 'fight' in input_data:
        input_data.drop('fight', axis=1, inplace=True)

    # Sort the columns to match the order during training
    input_data = input_data.reindex(sorted(input_data.columns), axis=1)

    # Make prediction
    prediction = clf.predict(input_data)
    return prediction
