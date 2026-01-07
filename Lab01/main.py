#   EECS 210 Assignment 1
#   Samuel Harrison 3042384
#   demonstrates logical operator's equalities
#   1/18/23

def first_law():

    #   this first part shows off De Morgan's first law
    print("De Morgan's First Law")

    #   it would be pointless to post this every header, but each print after a title of said law or equivalency is
    #   the table header
    print('p # q # (!p * !q) # !(p + q)')

    # T T
    p = True
    q = True

    #   prints both p and q, then follows it up with the De Morgan's Law equivalencies
    #   this shows that !p*!q=!(p+q)
    print('True True', not p or not q, not (p and q))

    # T F
    p = True
    q = False

    print('True False', not p or not q, not (p and q))

    # F T
    p = False
    q = True

    print('False True', not p or not q, not (p and q))

    # F F
    p = False
    q = False

    print('False False', not p or not q, not (p and q))

def second_law():

    #   adds separating line
    print("--------------------\nDe Morgan's Second Law")

    print('p # q # (!p + !q) # !(p * q)')

    # T T
    p = True
    q = True

    #   shows that !p+!q=!(p*q)
    print('True True', not p and not q, not (p or q))

    # T F
    p = True
    q = False

    print('True False', not p and not q, not (p or q))

    # F T
    p = False
    q = True

    print('False True', not p and not q, not (p or q))

    # F F
    p = False
    q = False

    print('False False', not p and not q, not (p or q))

def first_associative_law():

    print("--------------------\nFirst Associative Law")

    print('p # q # r # (p + q) + r # p + (q + r)')

    # T T T
    p = True
    q = True
    r = True

    #   adds the additional value of r, shows that (p+q)+r=p+(q+r)
    print('True True True', (p and q) and r, p and (q and r))

    # T T F
    p = True
    q = True
    r = False

    print('True True False', (p and q) and r, p and (q and r))

    # T F T
    p = True
    q = False
    r = True

    print('True False True', (p and q) and r, p and (q and r))

    # T F F
    p = True
    q = False
    r = False

    print('True False False', (p and q) and r, p and (q and r))

    # F T T
    p = False
    q = True
    r = True

    print('False True True', (p and q) and r, p and (q and r))

    # F T F
    p = False
    q = True
    r = False

    print('False True False', (p and q) and r, p and (q and r))

    # F F T
    p = False
    q = False
    r = True

    print('False False True', (p and q) and r, p and (q and r))

    # F F F
    p = False
    q = False
    r = False

    print('False False False', (p and q) and r, p and (q and r))

def second_associative_law():

    print("--------------------\nSecond Associative Law")

    print('p # q # r # (p * q) * r # p * (q * r)')

    # T T T
    p = True
    q = True
    r = True

    #   shows that (p*q)*r=p*(q*r)
    print('True True True', (p or q) or r, p or (q or r))

    # T T F
    p = True
    q = True
    r = False

    print('True True False', (p or q) or r, p or (q or r))

    # T F T
    p = True
    q = False
    r = True

    print('True False True', (p or q) or r, p or (q or r))

    # T F F
    p = True
    q = False
    r = False

    print('True False False', (p or q) or r, p or (q or r))

    # F T T
    p = False
    q = True
    r = True

    print('False True True', (p or q) or r, p or (q or r))

    # F T F
    p = False
    q = True
    r = False

    print('False True False', (p or q) or r, p or (q or r))

    # F F T
    p = False
    q = False
    r = True

    print('False False True', (p or q) or r, p or (q or r))

    # F F F
    p = False
    q = False
    r = False

    print('False False False', (p or q) or r, p or (q or r))

def other1():

    print("--------------------\n((p * q) + (p -> r) + (q -> r)) -> r = True")

    print('p # q # r # r if (p or q) and (r if p else True) and (r if q else True) else True # True')

    # T T T
    p = True
    q = True
    r = True

    #   this uses if statements to fulfill implication logic as I could not find an alternative
    #   it shows that (p*q)+(p->r)+(q->r)) -> = True, showing all outputs to be True
    print('True True True', r if (p or q) and (r if p else True) and (r if q else True) else True, True)

    # T T T
    p = True
    q = True
    r = False

    print('True True False', r if (p or q) and (r if p else True) and (r if q else True) else True, True)

    # T T T
    p = True
    q = False
    r = True

    print('True False True', r if (p or q) and (r if p else True) and (r if q else True) else True, True)

    # T T T
    p = True
    q = False
    r = False

    print('True False False', r if (p or q) and (r if p else True) and (r if q else True) else True, True)

    # T T T
    p = False
    q = True
    r = True

    print('False True True', r if (p or q) and (r if p else True) and (r if q else True) else True, True)

    # T T T
    p = False
    q = True
    r = False

    print('False True False', r if (p or q) and (r if p else True) and (r if q else True) else True, True)

    # T T T
    p = False
    q = False
    r = True

    print('False False True', r if (p or q) and (r if p else True) and (r if q else True) else True, True)

    # T T T
    p = False
    q = False
    r = False

    print('False False False', r if (p or q) and (r if p else True) and (r if q else True) else True, True)

def other2():

    print("--------------------\np <-> q = (p -> q) + (q -> p)")

    print('p # q # p <-> q # (p -> q) + (q -> p)')

    # T T
    p = True
    q = True

    #   this uses both implication and biconditional logic to give the outputted table equivalency
    #   this means that p and q need to be the same for a true outcome, which equals the implication
    #   p<->q=p->q+q->p
    print('True True', True if p + q == 0 or p + q == 2 else False, (q if p else True) and (p if q else True))

    # T F
    p = True
    q = False

    print('True False', True if p + q == 0 or p + q == 2 else False, (q if p else True) and (p if q else True))

    # F T
    p = False
    q = True

    print('False True', True if p + q == 0 or p + q == 2 else False, (q if p else True) and (p if q else True))

    # F F
    p = False
    q = False

    print('False False', True if p + q == 0 or p + q == 2 else False, (q if p else True) and (p if q else True))

#   this was not needed, and neither was the function design to receive the same result, but I am used to this formatting
#   to identify the main function
if __name__ == '__main__':
    first_law()
    second_law()
    first_associative_law()
    second_associative_law()
    other1()
    other2()
