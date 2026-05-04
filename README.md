## Inteligentny Geralt: Pathfinding and AI Agent
A visualization of an intelligent agent (Geralt) navigating a map to hunt monsters. This project showcases the implementation and comparison of various search algorithms and AI techniques within a simulated environment.
It was developed for the Artificial Intelligence course during Computer Science studies at Adam Mickiewicz University.

## Key Features

* Pathfinding Algorithms: Implementation of core search strategies:
* BFS (Breadth-First Search) – finding the shortest path in unweighted graphs.
   * A* (A-Star) – optimized heuristic search for efficient navigation.
* Genetic Algorithm (GA): Used for optimization and evolving agent behavior.
* Decision Making:
* Decision Tree: Logic-based approach for the Witcher's actions.
   * Neural Networks: Integration of predictive models for agent decision-making.
   * Prolog Integration: Using logic programming for rule-based systems.
* Witcher Universe Mechanics: Elements like oils, monster-specific data, and zones that affect the agent's behavior.

##  Tech Stack

* Language: Python
* Libraries: pandas, numpy, sklearn, pygame, tensorflow, OpenCV, matplotlib, pytholog 
* Logic: Prolog integration.

##  Project Structure

* a_star.py / bfs.py: Core navigation logic.
* ga.py: Genetic Algorithm implementation.
* decision_tree.py: Script for generating and testing decision trees.
* neuralNetworkModel.py: Neural network architecture and training logic.
* prolog.py: Logic-based reasoning component.
* witcher_data.csv: Dataset used for training and decision-making.

##  How to Run

   1. Clone the repository:
   
   git clone https://github.com/alextarisa/InteligentnyGeralt.git
   
   2. Install dependencies:
   
   pip install -r requirements.txt
   
   3. Run the main simulation:
   
   python main.py
   
   
##  What We Learned
Through this project, we gained hands-on experience in:

* Implementing classic AI algorithms from scratch.
* Bridging different AI paradigms (Symbolic AI/Prolog vs. Connectionism/Neural Networks).
* Data-driven development using CSV datasets to influence agent behavior.


