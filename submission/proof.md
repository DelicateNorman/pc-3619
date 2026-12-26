---
title: "A partial Maxwell bound for moving interfaces and contact sensing"
author: "Xinglang Zhang and Zhiqing Cui"
date: "Physics Commons PC-3619"
---

# Partial result: the best attainable detection limit remains open

The lower bound is for a fixed channel readout and a prescribed motion or real permittivity change inside the design ball. In the example the certified floor $10^{-11}$ is more than eight orders of magnitude below the sphere threshold $0.00665267768\ldots$. No geometry is shown to approach that floor. Equations (10)–(11) require the full channel amplitude on a contour; they do not yet give a threshold from quasinormal-mode (QNM) data alone.

We give a positive detection floor and a local contour decomposition **for the same experiment**. The floor applies to three-dimensional vacuum scattering by arbitrary measurable arrangements of a fixed finite palette of lossy scalar materials. The perturbation can move all interfaces, add a lossless permittivity profile anywhere including in contact with those interfaces, or do both. There is no area, gap, curvature, feature-size, mode-spacing or quality-factor constraint. A sphere example has two certified poles in the selected expansion disk and a certified finite-band threshold. The bound need not be tight.

We specify the readout and perturbation as allowed by [the problem](https://openrsi.foundation/openrsi-physics/commons/p/PC-003619/). This does not treat every passive medium or shape path. We require positive loss where the unperturbed contrast is nonzero, a prescribed globally regular displacement field for shape motion, and local analytic frequency dependence for the QNM statement. In particular the shape result does not cover topology change, arbitrary independent rearrangements of the materials, or a moving lossless solid in vacuum.

**Protocol.** Take $e^{-i\omega t}$, vacuum speed and impedance one, wave number $k=\omega$, a compact positive frequency interval $I$ and a nonnegative spectral density $w$ of integral one on $I$. Fix unit incoming and observed outgoing channels $a,b$ in the space of square-integrable tangential vector fields on the unit sphere. They are fixed angular modes, with the incoming direction labeled by wave vector. These include reflection measurements, for example illumination from one hemisphere and detection into that same hemisphere, or reflection of an incoming spherical mode into its outgoing partner. Use the unit incident power convention derived below. With $S_p(k)$ the scattering matrix including free propagation, set
$$
 s_p(k)=\langle b,S_p(k)a\rangle,\qquad
 P(p)=\int_I w(k)|s_p(k)|^2\,dk,\qquad
 D_{\rm det}=\inf\{p>0: |P(p)-P(0)|\ge3\sigma\}.                    \tag{1}
$$
Take the infimum over the specified parameter range, with empty infimum infinity. The baseline is known and $\sigma>0$ is the additive standard deviation on the normalized final statistic. The measurement is fixed as the design varies. This is a one-sided finite-change power test. A convention doubling a peak-offset estimate for a shifted symmetric line has a different calibration. Equation (1) needs no association of peaks between the two states.

**Design.** Let $\Omega$ be a ball of diameter $d$ and volume $V$. A measurable pattern assigns to each point a scalar susceptibility $\chi(x,k)$ from vacuum and a fixed finite palette with $\operatorname{Im}\chi_m(k)>0$. Outside the ball the medium is vacuum. The unperturbed relative permittivity is $\epsilon=1+\chi$, and relative permeability is one. Take continuous palette data on $I$. Use
$$
 L=\max_{m,k} |\chi_m(k)|/\sqrt{\operatorname{Im}\chi_m(k)},\qquad
 E_*=\max(1,\max_{m,k}|1+\chi_m(k)|),
$$
where the material maxima omit vacuum.

Choose a real $C^1$ vector field $X$ compactly supported in $\Omega$ and a bounded real profile $q(x,k)$ continuous in frequency in $L^\infty$ and supported in $\Omega$, with $Q=\|q\|_\infty$ and $l=\|\nabla X\|_\infty$ in matrix operator norm. The state at $p$ in physical coordinates is
$$
 F_p(x)=x+pX(x),\qquad
 \epsilon_p(F_p(x),k)=\epsilon(x,k)+p q(x,k),\qquad \mu_p=1 .         \tag{2}
$$
Allow compact support also in the closed ball with $X$ globally $C^1$ and zero outside. Take $t=pl<1$. The map is a diffeomorphism equal to the identity outside the ball. Indeed $x=y-pX(x)$ is a contraction equation, and all singular values of $DF_p$ lie in $[1-t,1+t]$.

**Theorem.** Evaluate the following constants at the maximum wave number in $I$:
$$
 g=1+\frac{(kd)^2}2(1+kd/3),\quad c=kd+(kd)^2/2,\quad
 W=\sqrt{g^2+c^2},\qquad
 U=\sqrt{k^3 V/(2\pi)}+WL/2 .
$$
For $t<1$, $WpQ<1$, set
$$
 \alpha=\frac{(1-t)^2}{1+t},\qquad \beta=\frac{(1+t)^2}{1-t},\qquad
 B(p)=\frac{4U^2[(\beta-1) E_*+\beta pQ]}{\sqrt{\alpha}\,(1-WpQ)} .
$$
For every permitted geometry,
$$
 |P(p)-P(0)|\le\min(1,B(p)).                                         \tag{3}
$$
Consequently the first solution of $B(p)=3\sigma$ bounds the optimum $D_{\rm det}$ from below. This root exists strictly inside the stated small-change range when $l+Q>0$, by monotonicity and divergence at the upper end. If both vanish there is no signal. For $X=0$ and $Q>0$ the lower bound simplifies to
$$
 D_{\rm det}\ge\frac{3\sigma}{Q(4U^2+3\sigma W)} .                  \tag{4}
$$
No loss in the region of $q$ appears in a denominator. For a pure shape change $Q=0$, the leading small-noise floor is $\sigma/(4 U^2 E_* l)$. In general, the movement of a sharp interface in (2) need not be small in the supremum norm of permittivity in physical coordinates.

# Free-space normalization and field estimates

Write $u=(E,H)$ and represent electric and magnetic contrast polarizations by $j=(P_e,P_m)$. Inner products conjugate their first entry. Let $\Pi_n=I-nn^T$, $c_k=k^{3/2}/(4\pi)$ and
$$
 Rj(n)=c_k\int_\Omega e^{-ikn\cdot x}[\Pi_n P_e(x)-n\times P_m(x)]\,dx .
$$
The incident field for channel $a$ is $f=R^*a$, the superposition of plane waves with electric and magnetic factors $(a(n),n\times a(n))$ and weight $c_k$. For $g_k(r)=e^{ikr}/(4\pi r)$, use the convolution operators
$$
 G=(k^2 I+\nabla\nabla^T)g_k,\quad C=ik\nabla g_k\times,\quad
 \mathcal B=\begin{pmatrix}G&C\\-C&G\end{pmatrix}.
$$
Polarizations are extended by zero and fields restricted to the ball. The Maxwell equations $\nabla\times E=ik(H+P_m)$ and $\nabla\times H=-ik(E+P_e)$ give
$$
 u=f+\mathcal B j,\quad j=\nu u,\quad
 \nu=\operatorname{diag}(\epsilon-I,\mu-I),\qquad S a=a+2iRj .        \tag{5}
$$
Scalar entries here and below stand for scalar matrices. The volume representation follows by solving the two outgoing curl-curl equations in vacuum. In the converse direction substitution of the kernels gives both first-order equations distributionally. The scattered electric amplitude multiplying $e^{ikr}/r$ is $k^2Rj/(4\pi c_k)$. The outgoing and incoming coefficients of the incident electric field at direction $n$ are $2\pi c_k a(n)/(ik)$ and $-2\pi c_k a(-n)/(ik)$ by spherical stationary phase. Their common normalization yields the last formula in (5) and the ratio of output to incident power is the squared channel norm. Equivalently rescale all fields by the same factor for one physical unit of input power. The formulas extend from smooth channels by density.

Indeed
$$
 (\mathcal B-\mathcal B^*)/(2i)=R^*R.
$$
Apply the kernel derivatives to $\operatorname{Im}g_k=k\int_{S^2} e^{ikn\cdot x}\,dn/(16\pi^2)$. The diagonal factors are $\Pi_n$ and the upper and lower off-diagonal factors are $-n\times$ and $n\times$. Expanding (5) now gives
$$
 \|Sa\|^2=1-4\operatorname{Im}\langle u,j\rangle .                    \tag{6}
$$
This uses the unit incident channel, and implies contractivity for passive states.

**The contact term.** The static part of $G$ is $-T$, the compression of the Fourier projection with symbol $\xi\xi^T/|\xi|^2$. Thus $0\preceq T\preceq I$ including the distributional self term. Write $G=-T+K$. For $z=kr$ the tangential and radial eigenvalues of $4\pi r^3K$ away from zero are
$$
 e^{iz}(z^2+iz-1)+1,\qquad 2e^{iz}(1-iz)-2 .
$$
They vanish at zero, and the moduli of their derivatives for $z\ge0$ are bounded by $z+z^2$ and $2z$. The subtracted scalar Green kernel has bounded first derivatives at small positive radius, so no additional delta distribution arises in the difference. Consequently
$$
 \|K(x)\|\le\frac{k^2(1+kd/3)}{4\pi |x|},\qquad
 \|C(x)\|\le\frac{k(1+k|x|)}{4\pi |x|^2}.
$$
Integrate these bounds over the radius-$d$ ball about either variable and apply the Schur test. Then $\|G\|\le g$, $\|C\|\le c$ and $\|\mathcal B(P_e,0)\|\le W\|P_e\|$ on $L^2$. In particular the full electric transfer remains bounded **at contact**. A square-integral estimate of the unsubtracted dyadic kernel would fail there.

**Solvability.** In physical coordinates set $m=\epsilon_p-1$. The electric equation is $(I-Gm)E=f_e$. Its static factor $I+Tm$ is invertible. At each real frequency all values of $1+m$ and the number one lie in a common rotated open right half-plane, uniformly away from its boundary. This holds because $pQ<1$ and all nonvacuum palette losses are strictly positive. For $A=T^{1/2}$ write
$$
 I+AmA=(I-T)+A(1+m)A .
$$
After the same rotation its real part dominates a positive multiple of $I$. Inverting this coercive operator gives $(I+Tm)^{-1}=I-A(I+AmA)^{-1}Am$. Since $K$ has square-integrable kernel the full equation is Fredholm of index zero. In the homogeneous equation (6) has zero incident term, so the field vanishes in every lossy component. The remaining polarization is only $p(q\circ F_p^{-1})E$, and $g pQ<1$ forces $E=0$. This proves existence and uniqueness.

**Physical field bound.** In (2) the prescribed variation $pq$ is real. By (6) the part of the physical polarization from the transported original susceptibility has $L^2$ norm at most $L/2$. The remaining part has norm at most $pQ\|u\|$. The incident norm is at most $\sqrt{k^3V/(2\pi)}$ by spherical Cauchy-Schwarz on both components. Hence
$$
 \|u_p^{\rm phys}\|\le U/(1-WpQ).                                   \tag{7}
$$
All the quantities here are uniform in the arrangement of the materials and the unit input.

# A comparison that moves the interfaces

Write $J=DF_p$, $D=(\det J)J^{-1}J^{-T}$. Pull the physical fields back by $J^T$ on both $E$ and $H$, evaluating at $F_p(x)$. The transformed tensors are
$$
 \widetilde\epsilon_p=(\epsilon+pq)D,\qquad
 \widetilde\mu_p=D .
$$
Indeed $\nabla\times[J^T E(F_p)]=(\det J)J^{-1}(\nabla\times E)(F_p)$ by the chain rule and the cross-product cofactor formula. This follows first for smooth fields and maps and then distributionally by local smoothing. The fields and their curls are locally square integrable, so simultaneous convergence of the compositions follows by smooth approximation and the uniform Jacobian bounds. The incident and outgoing channels are unchanged outside the ball.

The eigenvalues of $D$ are products of two singular values divided by the third, hence lie in $[\alpha,\beta]$. Since $\beta-1\ge1-\alpha$ and the norm of $J^T$ after accounting for volume change is at most $\alpha^{-1/2}$, the transformed contrast matrix from (5) and the pulled-back field satisfy
$$
 \|\widetilde\nu_p-\nu_0\|_\infty\le(\beta-1)E_*+\beta pQ,\qquad
 \|\widetilde u_p\|\le U/[\sqrt\alpha(1-WpQ)].                       \tag{8}
$$

For the reverse experiment use $b_{\rm rev}(n)=\overline{b(-n)}$ in state $p$. If $\mathcal J(E,H)=(\overline E,-\overline H)$ and $v=\mathcal J\widetilde u_p^{\rm rev}$, then
$$
 v=R^* b+\mathcal B^*\widetilde\nu_p^* v .
$$
This follows directly from the kernels, the real symmetric metric tensor, and $\mathcal J R^* b_{\rm rev}=R^* b$. Subtract (5) at the two states for incident channel $a$, writing $\Delta j=\widetilde j_p-j_0$. As $\widetilde u_p-u_0=\mathcal B\Delta j$,
$$
 s_p-s_0=2i\langle R^* b,\Delta j\rangle
        =2i\langle v,(\widetilde\nu_p-\nu_0)u_0\rangle .              \tag{9}
$$
The field bounds (7) and (8) yield $2|s_p-s_0|\le B(p)$. Contractivity then gives (3) after averaging. Both transformed tensors in (8) matter even though the physical material has unit permeability.

# Finite-band Cauchy decomposition with a background

For this part assume the susceptibility functions and $q$ extend analytically in frequency near $I$, in $L^\infty$ for spatial profiles. Fix a state in the small-change interval of (3). In physical coordinates the decomposition $G=-T+K(k)$ is analytic in $k$ with $K(k)$ compact. Indeed on every compact complex frequency set the same cancellation at $r=0$ gives an integrable squared majorant $C/r^2$, also locally for derivatives by Cauchy's estimate. Use a connected open set containing $I$ where the material functions are analytic and $I+Tm$ is invertible. Such a neighborhood exists by the static argument and continuity. Its extent is not inferred from real-frequency passivity alone.

On this set $I-Gm$ factors into an invertible analytic factor and identity minus an analytic compact operator. The analytic Fredholm theorem applies because of real-frequency solvability. The inverse is meromorphic and has finite-rank principal parts. In this application one can see the local reduction by approximating the compact operator at a point in norm by a finite-rank operator. In a neighborhood, invert identity minus the small remainder by a Neumann series and solve the remaining finite matrix system by its determinant. The determinant cannot be identically zero in any such patch along a path from $I$, by continuation across overlapping patches. The scalar $s_p$ therefore has a meromorphic extension. Continue the incoming plane-wave and outgoing integral kernels by their explicit exponentials, keeping $a$ and $\bar b$ fixed. The two factors $c_k$ occur as the analytic product $k^3/(16\pi^2)$. One need not analytically continue a Hilbert adjoint.

A leading negative Laurent coefficient of the electric field at a pole solves the homogeneous outgoing volume equation at that frequency. These are QNM contributions in the analytic continuation sense. Dark modes can drop out of $s_p$. Higher-order poles require the full principal part. This argument does not require a global completeness assertion for outgoing modes.

**Data needed.** Equations (10)–(11) are a Cauchy contour decomposition. To compute the background coefficients $b_m$ in this construction one needs the full $s_p(z)$ on the contour in each state, and the error estimate uses a bound there. The pole locations and principal parts in the disk do not supply this analytic background. Hence this calculation is not a detection-limit prediction from QNM data alone.

**Formula.** On a disk $|z-z_c|\le R_c$ in this domain with pole-free boundary $\Gamma$, take a real subinterval $J$ in $|k-z_c|\le\rho R_c$, $\rho<1$. Write the visible principal parts as $\sum_{\lambda,h}a_{\lambda h}(k-\lambda)^{-h}$. Cauchy's formula with residues gives
$$
 \begin{aligned}
 s_p(k)&=\sum_{\lambda,h}\frac{a_{\lambda h}}{(k-\lambda)^h}
      +\sum_{m=0}^{N-1} b_m(k-z_c)^m+e_N(k),\\
 b_m&=\frac{1}{2\pi i}\int_\Gamma
              \frac{s_p(z)}{(z-z_c)^{m+1}}\,dz,\qquad
 |e_N(k)|\le\eta=\sup_\Gamma |s_p|\,\frac{\rho^N}{1-\rho}.
 \end{aligned}                                                        \tag{10}
$$
Indeed the contour integral with denominator $z-k$ equals $s_p(k)$ minus the principal parts evaluated at $k$. Expand that denominator geometrically on the outer contour. The bound holds even if the disk center is a pole. Individual principal coefficients follow by integrating $(z-\lambda)^{h-1}s_p(z)/(2\pi i)$ on a small counterclockwise loop.

For each state partition $I$ into finitely many such subintervals, using compactness. On $J$ let $\phi_\alpha$ be the listed pole and polynomial functions, $c_\alpha$ their coefficients and
$$
 H^J_{\alpha\beta}=\int_J w(k)\overline{\phi_\alpha(k)}\phi_\beta(k)\,dk .
$$
Then a finite-band detection expression is
$$
 D_{\rm det}=\inf\left\{p>0:
 \left|\lim_{N\to\infty}
 \left[\sum_J c^*H^J c\big|_p-\sum_J c^*H^J c\big|_0\right]\right|
 \ge3\sigma\right\}.                                                 \tag{11}
$$
Here the search is within a range where the stated modal assumptions hold. For the full search one may extend the calculation wherever the same solvability and analytic factorization hold. The limit is taken **before** the threshold test, with no assumption of a transversal crossing. For each state the error in the finite sum is bounded by
$\sum_J(\int_J w)(2\eta_J+\eta_J^2)$ from $|s_p|\le1$. Add the two errors when testing a change. Thus strict exclusion on an interval and strict detection at a point can be certified with enclosure data. Numerical integration and pole localization errors must also be accounted for when used. With constant spectral weight the Gram integrals reduce by partial fractions to powers and continuous logarithms. This expression retains interference both among modes and with the background. Neither a derivative of an individual eigenfrequency nor an isolated-resonance linewidth occurs.

# A moving lossy sphere, with two broad poles

Choose $\Omega$ the radius-two ball, $\epsilon=n^2$, $n=2+i/8$ for the sole material, and vacuum elsewhere. This is a constant-coefficient passive **band model**. No global causal dispersion extrapolation is asserted. Take $q=0$, $X(x)=x\,u(|x|)$, where $u=1$ through radius one, $u=1-3v^2+2v^3$ for $v=|x|-1$ between zero and one, and $u=0$ from radius two onwards. This is $C^1$ with $l\le4$. Fix $I=[1,3.4]$, $w=1/2.4$, $\sigma=0.001$, $0\le p\le0.01$ and
$$
 a(\hat x)=b(\hat x)=\sqrt{3/(8\pi)}\,\hat x\times e_3 .
$$
This is a radial reflection measurement, in a transverse electric spherical channel of angular degree one. By (3), using the upper estimate $l=4$,
$$
 B(10^{-11})<0.00249<3\sigma ,
$$
so **every** measurable arrangement of this palette with the same motion and readout has detection limit at least $10^{-11}$. The bound is conservative. We now compute a particular sensor, the material ball of initial radius one, moving to radius $1+p$. It gives
$$
 0.00665267768 < D_{\rm det}^{\rm sphere} < 0.00665267769 .            \tag{12}
$$

**Radial solution.** Put $z=(1+p)k$, $\psi(x)=\sin(x)/x-\cos(x)$ and $\xi_\pm(x)=-e^{\pm ix}(1\pm i/x)$. For $E=e(r)a(\hat x)$ the curl equations give $(re)''+[\epsilon k^2-2/r^2](re)=0$ in each constant region, with $re,(re)'$ continuous. For instance this follows componentwise from the vector Helmholtz equation, since $E$ is divergence free and the angular components have degree one. Tangential magnetic continuity gives the derivative condition. Use $re$ proportional to $\psi(nkr)$ inside and $\xi_-(kr)+s_p(k)\xi_+(kr)$ outside. The incident Herglotz electric wave is $4\pi i c_k j_1(kr)a(\hat x)$, from differentiating the scalar spherical average, and $xj_1(x)=\psi(x)=(\xi_-+\xi_+)/2$. Thus the coefficient convention is exactly that of (5). Matching gives
$$
 \begin{aligned}
 s_p(k)&=s(z)=-\frac{\xi_-'(z)\psi(nz)-n\xi_-(z)\psi'(nz)}
                       {\xi_+'(z)\psi(nz)-n\xi_+(z)\psi'(nz)}
              =e^{-2iz}\frac{h_-(z)}{h_+(z)},\\
 h_\pm(z)&=\cos(nz)+(n-1/n)\sin(nz)/z\mp i n\sin(nz).
 \end{aligned}                                                       \tag{13}
$$
For instance the denominator simplifies using $\psi'(x)=\sin(x)-\psi(x)/x$.

**Enclosure details.** Use (10) in the scaled variable $z$ on the disk with center $2.2$ and radius $1.7$. Its interior contains exactly two simple channel poles, approximately
$$
 1.39570089643-0.28408318013 i,\qquad
 3.01487362544-0.44206209136 i .
$$
The denominator is entire after removing the singularity at zero. The accompanying ball arithmetic script checks the winding of $h_+$ on this circle and two disjoint interior circles of radius $10^{-24}$ about decimal centers. Each arc maps into a rectangle excluding zero. Within such a convex rectangle the argument change is the principal increment determined by its endpoints. The resulting integer windings are respectively two, one and one. On both small disks $h_-$ and $h_+'$ are nonzero. On the outer circle $|s|<10^4$, and $|z-2.2|\le1.234$ for the entire parameter and frequency range. Thus $N=160$ gives an amplitude remainder below $10^{-17}$ in (10). The pole principal parts alone give baseline power between $0.38162$ and $0.38164$, whereas the full baseline lies between $0.40266$ and $0.40268$.

For (12) the script encloses the power directly from (13) by rigorous complex ball quadrature. The real intensity has meromorphic extension $s(z)\overline{s(\bar z)}$. If $A=1$, $B=3.4$ and $t=1+p$, changing frequency variable gives
$$
 tP'(p)=\frac{B|s(tB)|^2-A|s(tA)|^2}{B-A}-P(p) .
$$
The numerator is strictly negative over the whole search interval by 2048 subinterval enclosures. Enclosing the threshold differences at both reported endpoints therefore proves the first crossing. Four deliberately altered checks cover wrong pole count, wrong contour bound, wrong crossing bracket and an overstated floor from (3).

**First crossing without the background.** Following the [reviewer's comparison](https://github.com/OpenRSI-Foundation/physics-commons/issues/9157#issuecomment-8106317366), let $s_2$ consist of just the two principal parts in the scaled variable. Use its own power $P_2(0)$ as the baseline for that surrogate. We obtain
$$
 0.00839088006 < D_2 < 0.00839088008,\qquad
 1.26 < D_2/D_{\rm det}^{\rm sphere} < 1.27 .
$$
To certify **first** crossing one must change the monotonicity argument: the endpoint term now has the opposite sign. In 2048 subintervals the script verifies
$$
 0<\frac{B|s_2(tB)|^2-A|s_2(tA)|^2}{B-A}<P_2(0)/1.01
 \qquad(1\le t=1+p\le1.01).
$$
This is the derivative of $tP_2(t-1)$, so $P_2(p)\ge P_2(0)/1.01$ and consequently $P_2'(p)<0$. Ball quadrature at the two stated endpoints brackets the power drop $0.003$. Using (12) instead as a bracket for the surrogate fails the check. Independent small-loop residue extraction and Gauss quadrature give a threshold ratio of about $1.26128$. Dropping the analytic background is thus materially different from controlling its truncation in (10).

For independent numerical controls the second script solves the matching system using spherical Bessel and Neumann functions, reconstructs (10) by contour quadrature and evaluates (9) separately by volume integration at five frequencies. For the latter, on a sphere at original radius $r$ write the transformed radius as $tr$ and its radial derivative as $w_r$. The tangential metric eigenvalue is $w_r$, the radial one $t^2/w_r$. For the normalized angular mode the squared angular norm of its surface curl is two. The angular electric component is $e$ and the tangential and radial magnetic factors are $(re)'/(ikr)$ and $\sqrt2 e/(ikr)$ up to fixed orientation signs. The reverse illumination is $-a$. This yields the electric and magnetic terms implemented in the script. A second test keeps the interface fixed and adds the real permittivity change $\pm0.001$ in the touching shell $1<r<2$. Four matching conditions at the two radii independently check the lossless contact term of (9). These floating-point comparisons supplement the enclosures.

# Relation to earlier work

[Miller and Monticone, Sec. 5.8, OQ 17](https://arxiv.org/abs/2605.24738v2) pose the detection question. [Zschiedrich et al.](https://arxiv.org/abs/1802.01871v2) and [Binkowski et al.](https://arxiv.org/abs/2003.11305v2) develop contour methods for resonant and background contributions including optical far fields. We use this approach with a local meromorphic justification, a finite-band power expression and a truncation estimate. Neither the use of contour projections nor the spherical scattering solution is new.

[Qian, submission 7055](https://github.com/OpenRSI-Foundation/physics-commons/issues/7055) gives the separated-volume result and a conditional pole test. [Zanotto, Morichetti and Melloni](https://arxiv.org/abs/1810.03451) and [Nadarloo and Gholami Ahangaran, Theorem 1](https://arxiv.org/abs/2612.01536) give related material limits for absorbing tuners. The latter explicitly discusses the issue with sharp moving interfaces in the supremum norm. Our additional estimate (3) uses a whole-volume singular-integral bound and a simultaneous transformation of electric and magnetic terms. It still gives a positive floor for a lossless added contrast touching a lossy pattern, and for moving discontinuities with unbounded interface complexity. It does not establish sharpness or a positive uniform bound as the fixed palette becomes lossless.
