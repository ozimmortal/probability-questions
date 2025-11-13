import math

'''
     If P(A) =0.4 and P(B) = 0.7 and P(A n B) = 0.3 then find
        a) P(A U B)
        b) P(A' ∩ B')
        c) P (A ∩ B')
        d) P (A' ∩B)
        e) P(A' U B')
        f) P(A')
'''
pA = 0.4 # probability of A
pB = 0.7 # probability of B
pAandB = 0.3 # probabilt of A intersection B


# Solution a  pAorB = P(A U B) = p(A) + p(B) - p(A n B)

pAorB = pA + pB - pAandB # result

print(pAorB)






