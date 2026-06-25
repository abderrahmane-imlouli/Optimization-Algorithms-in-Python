from pulp import LpMaximize, LpProblem, LpVariable, value

# Création du problème de maximisation
problem = LpProblem("Maximisation_du_revenu", LpMaximize)

# Variables : hectares de blé (x1) et de maïs (x2)
x1 = LpVariable("p1", lowBound=0)  # Hectares de blé (x1 >= 0)
x2 = LpVariable("p2", lowBound=0)  # Hectares de maïs (x2 >= 0)
x3 = LpVariable("p3", lowBound=0)  # Hectares de maïs (x2 >= 0)

# Fonction objectif : maximiser le revenu Z = 300x1 + 250x2
problem += 300 * x1 + 400 * x2 + 350 * x3, "Revenu total"

# Contraintes :
# 2x1 + 4x2 <= 100 (eau disponible)
problem += 2 * x1 + 5 * x2 + 2 * x3 <= 150, "Eau disponible"

# 3x1 + 2x2 <= 120 (heures de travail disponibles)
problem += 4 * x1 + 2 * x2  + 5 * x3<= 200, "Travail disponible"

# Résolution du problème
problem.solve()

# Affichage des résultats
print(f"Quantité optimale de p1 à cultiver: {x1.varValue} unit ")
print(f"Quantité optimale de p2 à cultiver: {x2.varValue} unit ")
print(f"Quantité optimale de p3 à cultiver: {x3.varValue} unit ")
print(f"Revenu total maximal: {value(problem.objective)} euros")	

