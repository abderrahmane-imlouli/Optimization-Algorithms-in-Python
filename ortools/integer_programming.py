from ortools.linear_solver import pywraplp
# Créer le solver pour un problème de maximisation linéaire
solver = pywraplp.Solver.CreateSolver('SCIP')
if not solver:
    print('Solver non disponible.')
exit()
# Définir les variables (x et y doivent être des entiers)
x = solver.IntVar(0.0, solver.infinity(), 'x')
y = solver.IntVar(0.0, solver.infinity(), 'y')
# Ajouter la fonction objectif : Max z = 3x + 2y
solver.Maximize(5 * x + 3 * y)
# Ajouter les contraintes :
solver.Add(4*x + 5 * y <= 15) # x + 2y <= 8
solver.Add(3 * x +6* y <= 20) # 2x + y <= 6
# Résoudre le problème
status = solver.Solve()
# Vérifier le statut et afficher les résultats
if status == pywraplp.Solver.OPTIMAL:
    print('Solution optimale trouvée :')
    print('x =', x.solution_value())
    print('y =', y.solution_value())
    print('Valeur optimale de z =', solver.Objective().Value())
else:
    print('Aucune solution optimale trouvée.')