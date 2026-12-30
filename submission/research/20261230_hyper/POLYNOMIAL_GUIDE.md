# Reading guide to the polynomial pressure theorem

30 December 2026. Start with the [statement and proof map](POLYNOMIAL_PRESSURE.md).
An [independent mathematical audit](../20261230_periodcheck/REVIEW.md)
of [these versions](../20261230_periodcheck/versions.txt)
found no blocking defect. The following details are part of the
argument when using the notes together. The scope is one regular
component of a polynomial squared roof under both physical laws.
Existence of that representation is an extra hypothesis.
## Order of the argument

1. A bounded positive quadratic component gives an ellipse.
   For degree three use [the real cubic proof](ODD_SPHERE.md)
   and Section 1 of the audit, including the first-exit envelope
   in each horizontal direction.
2. In degrees $d\ge4$, if every top multiplicity is at most
   $2(d-1)/3$, the [constant axial period](REPEATED_PERIOD.md)
   suffices. Continue to a generic joint large horizontal pole,
   resolving the two fixed rational sections before varying the
   observation. Use [the transport proof](PERIOD_TRANSPORT.md)
   with the local weights frozen at the initial point. Section 3
   of the audit details the rim displacement, principalization
   of the product ideal, and the switch between resolutions over
   their common complement.
3. In all other cases one real direction exceeds that threshold.
   Use the transverse pressure form of the statement. For $c=0$
   the required entire extension is constant. For $c\ne0$, the
   [high derivative argument](HIGH_PERIOD.md) applies also to
   **absent** isotropic roots, taking $m_0=0$. Indeed
   $m_0<(d+2)/6<2(d-1)/5$ in this case by conjugation and
   the high multiplicity. This is a single proof of polynomiality
   of the Newtonian potential whenever needed in the theorem.
   [A different entire-extension argument](ENTIRE_HORIZONTAL.md)
   can be omitted. For the projective family use Section 2 of the
   audit with its precise invariant-cycle and semisimplicity inputs.
   In particular monodromy is applied on compact fibers, after the
   odd restriction isomorphism. The two punctures on each crossing
   exceptional line are individually fixed. The product chart for
   the total family must include the excluded parameter values.
4. Use [transverse orders](TRANSVERSE_ORDERS.md) and Section 4
   of the audit. The coefficient in the axial derivative correction
   is common to every branch where it is needed. In degrees five
   and eight the [second direction](SECOND_DIRECTION.md) can require
   a separate exact subtraction. Its cutoff transition includes
   points with finite nonzero $h$, addressed explicitly there.
   The [adversarial examples](../20261230_periodcheck/REVIEW.md)
   in Section 6 of the audit and the [exact computations](../20261230_periodcheck/check.log)
   test the cancellations in degrees four, five and eight.
5. When the order argument forces one horizontal derivative of
   the roof to be affine, Section 5 of the audit supplies the
   regularity and normalization for the radial lift. Apply just
   the translation part of [the affine support theorem](DILATION_SUPPORT.md).
   Otherwise the transported pressure period tends to zero
   uniformly on large circles, contradicting its positive value
   at the starting pole by the entire extension in step 3.
