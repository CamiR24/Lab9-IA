from task2_1 import prob_conjunta

def inferencia_marginal(query_a):
    total = 0.0

    # Iterar sobre todas las combinaciones de B y E
    for b in [0, 1]:
        for e in [0, 1]:
            total += prob_conjunta(b, e, query_a)

    return total

def calcular_prior_A():
    p_A_1 = inferencia_marginal(1)
    p_A_0 = inferencia_marginal(0)

    return p_A_0, p_A_1

p_A_0, p_A_1 = calcular_prior_A()

print("P(A=0):", p_A_0)
print("P(A=1):", p_A_1)