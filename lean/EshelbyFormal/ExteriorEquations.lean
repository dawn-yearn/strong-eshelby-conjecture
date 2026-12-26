module
public import Mathlib

public section

/-! Algebraic passage among differential identities in §5.
Input derivatives are formal jets in the indicated coordinates.  The analytic
identification of these jets with derivatives of the exterior fields is separate.
-/

namespace EshelbyFormal.Exterior

/-- Differentiate the inverse-coordinate equation for q once in X.
The hypotheses encode q_u=-p, q_Xu=-p_X, q_uu=-h_X and
g_X=-4q_X-2Xq_XX. The differentiated equation is written explicitly,
before eliminating those terms. -/
theorem differentiated_q
    (X h hx p px gx g qx qxx qxu qu quu qxxx qxxu qxuu : ℝ)
    (hqu : qu = -p) (hqxu : qxu = -px) (hquu : quu = -hx)
    (hgx : gx = -4*qx - 2*X*qxx)
    (hdiff :
      2*X*h*qxxx - 4*X*p*qxxu + g*qxuu +
      (2*h+2*X*hx)*qxx + (-4*p-4*X*px)*qxu + gx*quu +
      4*h*qxx + 4*hx*qx - 2*(1+p)*qxu - 2*px*qu = 0) :
      2*X*h*qxxx - 4*X*p*qxxu + g*qxuu +
      (6*h+4*X*hx)*qxx - (2+8*p+4*X*px)*qxu + 8*hx*qx = 0 := by
  rw [hqu, hqxu, hquu, hgx] at hdiff
  rw [hqxu]
  linear_combination hdiff

/-- The q_X equation transformed by Z=X² q_X: Eq. (5.2). -/
theorem Z_equation (X h hx p px g r rx rxx ru rxu ruu : ℝ) :
    let zx := 2*X*r + X^2*rx
    let zxx := 2*r + 4*X*rx + X^2*rxx
    let zu := X^2*ru
    let zxu := 2*X*ru + X^2*rxu
    let zuu := X^2*ruu
    2*X*h*zxx - 4*X*p*zxu + g*zuu +
      (-2*h+4*X*hx)*zx - (2+4*X*px)*zu =
    X^2 * (2*X*h*rxx - 4*X*p*rxu + g*ruu +
      (6*h+4*X*hx)*rx - (2+8*p+4*X*px)*ru + 8*hx*r) := by
  dsimp only
  ring

/-- Differentiate the Z equation to obtain (5.3), replacing the two mixed
terms using Z_u=X Q, X Q_X=Y_u-Q, and g_X Z_uu=2X h_XX Y.
These last equalities are differentiated first-order identities, not
new assumptions about the sought rigidity conclusion. -/
theorem Y_equation (X h hx hxx p px g gx zu zuu Y Yx Yu Yxx Yxu Yuu Q Qx : ℝ)
    (hQ : Q = -X*px)
    (hzu : zu = X*Q)
    (hQx : X*Qx = Yu-Q)
    (hterm : gx*zuu = 2*X*hxx*Y)
    (hdiff : 2*X*h*Yxx - 4*X*p*Yxu + g*Yuu +
      6*X*hx*Yx + (-2-4*p-8*X*px)*Yu +
      (2*hx+4*X*hxx)*Y + gx*zuu + 4*Qx*zu = 0) :
    2*X*h*Yxx - 4*X*p*Yxu + g*Yuu +
      6*X*hx*Yx + (-2-4*p+12*Q)*Yu +
      (2*hx+6*X*hxx)*Y = 4*Q^2 := by
  rw [hzu, hterm] at hdiff
  linear_combination hdiff + 8*Yu*hQ - 4*Q*hQx

/-- Auxiliary identity for the transformed drift coefficient, obtained
from the physical equation for u, with g*h_t=-g*k_t/k². -/
theorem drift_identity (X p pt px Q e ght : ℝ)
    (hQ : Q = -X*(px+p*pt)) (he : e = X*pt)
    (hu : ght = 2*X*p*pt - 2*X*px - 2*p + 3) :
    ght = 3 - 2*p + 2*Q + 4*p*e := by
  rw [hQ, he, hu]
  ring

/-- Principal and first-order coefficients under the inverse-coordinate
change, Eq. (5.4).  h_X/h= p_t and Dp=-Q/X are encoded as
e=X*Dh/h and X*Dp=-Q.  The principal cancellation is exact. -/
theorem transformed_Y (X t p dp e gh ght Q C Y Yx Yt Yxx Yxt Ytt : ℝ)
    (hgh : gh = 2*t+2*X*p^2)
    (hQ : X*dp = -Q)
    (hdrift : ght = 3 - 2*p + 2*Q + 4*p*e) :
    2*X*(Yxx + 2*p*Yxt + p^2*Ytt + dp*Yt)
      - 4*X*p*(Yxt + p*Ytt) - 4*p*e*Yt
      + gh*Ytt + ght*Yt
      + 6*e*(Yx + p*Yt) + (-2-4*p+12*Q)*Yt + C*Y =
    2*X*Yxx + 2*t*Ytt + 6*e*Yx +
      (1-6*p+12*Q+6*p*e)*Yt + C*Y := by
  rw [hgh, hdrift]
  linear_combination 2*Yt*hQ

/-- Zeroth-order coefficient under the same change of variables. -/
theorem zeroth_coefficient (X p pt pxt ptt : ℝ) :
    2*pt + 6*X*(pxt + p*ptt + pt^2) =
    2*pt + 6*X*pxt + 6*X*p*ptt + 6*X*pt^2 := by ring

#print axioms differentiated_q
#print axioms Z_equation
#print axioms Y_equation
#print axioms drift_identity
#print axioms transformed_Y
#print axioms zeroth_coefficient

end EshelbyFormal.Exterior
