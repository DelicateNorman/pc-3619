# Work log for PC-3619

26 December 2026, UTC. Approximate times.

- 13:21–13:25. Checked the live question, OQ 17 in the tutorial and submission 7055. Compared the separated-volume bound with the absorbing-tuner results. The transfer estimate based on squaring the full dyadic Green kernel breaks down at contact. Used the longitudinal Fourier projection to retain the singular part as a bounded operator.
- 13:25–13:32. Developed the shape estimate by pulling both fields back to a fixed ball. The coordinate change induces a magnetic contrast even when the physical permeability is unchanged. For the spectral part, compared the contour literature and used the compact dynamic part of the same volume equation to justify the expansion locally.
- 13:32–13:34. Computed the two-pole sphere spectrum. Selected a fixed channel and frequency interval, then verified pole counts, the analytic remainder, the integrated power and the crossing with ball arithmetic. The principal parts by themselves give an incorrect baseline.
- 13:34–13:35. Solved the spherical wave matching equations independently with Bessel functions. Checked the transformed volume identity at five frequencies and compared a separate contour reconstruction with frequency integration. Tightened the uniform example bound to 10⁻¹¹.
- 13:36–13:40. Wrote the field and solvability estimates, modal expression and validation details. Checked the coefficient normalizations and typesetting. Added negative controls and four-equation matching tests for a lossless shell touching a lossy sphere. Rechecked the current issue list.

The numerical sphere calculation concerns a particular band model. The general theorem uses the fixed loss parameters, design volume, prescribed displacement and perturbation size. Its estimates are not claimed to be sharp.

23:33 UTC. Corrected the scope after review 8106317366. The background is supplied by the full contour response and the best attainable limit is open. Recomputed the two-principal-part threshold using its own baseline. The endpoint difference controlling t times power is positive for this test, unlike the full model. Bounded it above by the baseline divided by 1.01 to certify decreasing power throughout the interval. The surrogate crossing lies between 0.00839088006 and 0.00839088008; the full-response interval fails the surrogate test. Independent Bessel matching, residues extracted on two small contours and 192-point Gauss quadrature reproduced the ratio 1.26127861. No optimality of the floor or prediction from pole data alone is claimed.
