# Parámetro base
epsilon = 0.01

# Probabilidades base
def P_B(b):
    return epsilon if b == 1 else 1 - epsilon

def P_E(e):
    return epsilon if e == 1 else 1 - epsilon

# Alarma determinista
def P_A_given_BE(a, b, e):
    alarma = 1 if (b == 1 or e == 1) else 0
    return 1.0 if a == alarma else 0.0

def prob_conjunta(b, e, a):
    return P_B(b) * P_E(e) * P_A_given_BE(a, b, e)