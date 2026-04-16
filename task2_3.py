# explain_away

from task2_1 import prob_conjunta
from tasl2_2 import inferencia_marginal

# 1️⃣ P(B=1 | A=1)
def P_B_given_A():

    # Numerador: P(B=1, A=1)
    numerador = 0.0
    for e in [0, 1]:
        numerador += prob_conjunta(1, e, 1)

    # Denominador: P(A=1)
    denominador = inferencia_marginal(1)

    return numerador / denominador


# 2️⃣ P(B=1 | A=1, E=1)
def P_B_given_AE():

    # Numerador: P(B=1, E=1, A=1)
    numerador = prob_conjunta(1, 1, 1)

    # Denominador: P(A=1, E=1)
    denominador = 0.0
    for b in [0, 1]:
        denominador += prob_conjunta(b, 1, 1)

    return numerador / denominador


# MAIN
if __name__ == "__main__":

    p1 = P_B_given_A()
    p2 = P_B_given_AE()

    print(f"P(B=1 | A=1): {p1:.4f}")
    print(f"P(B=1 | A=1, E=1): {p2:.4f}")