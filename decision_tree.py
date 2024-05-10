from sklearn.tree import DecisionTreeClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report
import pandas as pd
data = pd.read_csv('witcher.csv')

# Podziel dane na atrybuty (X) i etykiety (y)
X = data.drop('decyzja', axis=1)  # zakładając, że 'decyzja' to nazwa kolumny zawierającej etykiety
y = data['decyzja']

