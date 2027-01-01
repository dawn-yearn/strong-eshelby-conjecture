"""Independent rational checks for the two tables of Song v1.0.0 and shell rows.

No external project code. Python standard library. Coefficients in powers of t.
"""
from fractions import Fraction as F
from math import comb, factorial


def legendre(n, derivative=0):
    # Differentiate (t^2-1)^n via Rodrigues.
    return {
        2*i-n-derivative: F((-1)**(n-i)*comb(n, i)*factorial(2*i),
                              2**n*factorial(n)*factorial(2*i-n-derivative))
        for i in range((n+derivative+1)//2, n+1)
    }


def moment(n, m, p, j):
    return sum(c*(-1)**i*comb(p, i)/F(1+d+2*(j+i))
               for d, c in legendre(n, m).items() if d % 2 == 0
               for i in range(p+1))


def check():
    z = [[moment(n, 0, p, j) for p, j in [(4, 0), (4, 1), (4, 2), (5, 1), (6, 0)]]
         for n in [6, 8]]
    h = [[moment(n, 2, p, j) for p, j in [(4, 0), (4, 1), (6, 0), (6, 1)]]
         for n in [6, 8]]
    for label, table in [('zonal', z), ('order 2', h)]:
        print(label)
        for row in table:
            print(' '.join(map(str, row)))
    assert [z[0][i]+2*z[1][i] for i in (0, 3, 4)] == [F(-768, 85085), 0, F(-10240, 969969)]
    a, b, c, d = h[0]
    e, f, g, k = h[1]
    det = [a*g-c*e, a*k-d*e, b*g-c*f, b*k-d*f]
    norm = [x/det[0] for x in det]
    print('determinant', det[0], *(str(x) for x in norm))
    assert norm == [1, F(-2, 3), F(2, 17), F(7, 17)]
    assert 4*norm[3] > (norm[1]+norm[2])**2
    assert norm[1] != norm[2]
    for j in range(3, 101):
        for l in (j, j+2):
            assert legendre(l)[j]
    for t in [3, 4]:
        assert moment(2*t, 0, t, 0)
    print('OK')


if __name__ == '__main__':
    check()
