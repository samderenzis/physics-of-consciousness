## 14. The near-death tunnel

**Status:** the phenomenon is **Established** (many people report it, with recurring features); the neural explanation is **Contested** but has the most support; the extrapolation to a real physical tunnel in the second half of this section is **Speculative** and labelled as such throughout.

### Plain summary

Some people who come close to death, especially after cardiac arrest, later report a near-death experience (NDE): peace, leaving the body, a tunnel or dark space, a bright light, meeting deceased relatives, a life review, a boundary, and a return (Moody 1975). Bruce Greyson's 16-item NDE Scale scores these features; 7 or more counts as an NDE (Greyson 1983). Prospective studies of cardiac-arrest survivors find NDEs in roughly 10 to 20 % (van Lommel et al. 2001: 18 % of 344 patients; Parnia et al. 2014, AWARE: 9 % of those interviewed). The tunnel is one of the best-known features but not the most common, and it is reported less often outside Western accounts (Kellehear 1996; Kellehear 2008: "the tunnel experience was not described in most non-Western accounts"; in the largest prospective study, 19 of the 62 patients with an NDE, 31 %, reported moving through a tunnel, van Lommel et al. 2001, Table 2).

The leading physical explanation ties the tunnel to the geometry of the visual cortex. The map from the visual field to primary visual cortex is close to a complex logarithm, so simple stripes of activity on the cortex are seen as rings, rays and spirals in the visual field (Schwartz 1977; Ermentrout & Cowan 1979; Bressloff et al. 2001). When oxygen falls, inhibitory neurons fail first, the cortex becomes over-excitable and forms such stripes on its own, and the retina and periphery fail before the centre (tunnel vision in pilots under high G-forces; Whinnery 1997). A surge of synchronised gamma activity has been recorded in dying rats (Borjigin et al. 2013) and in two of four dying patients after ventilator withdrawal (Xu et al. 2023; the same public data set of four patients was reanalysed by Ramos et al. 2026, arXiv:2606.12600 [preprint], which reports brain-signal complexity collapsing as heart-signal complexity rose), and the AWARE II study recorded near-normal EEG activity (delta, theta and alpha) consistent with consciousness as long as 35 to 60 minutes into CPR, despite marked loss of brain oxygen (Parnia et al. 2023).

### Core formula

The complex-log map from a visual-field point $z=re^{i\phi}$ to cortex $w=x+iy$:

$$w=\ln z\quad\Longleftrightarrow\quad x=\ln r,\ \ y=\phi$$

- $r$: eccentricity (distance from the centre of gaze); $\phi$: polar angle; $x,y$: cortical coordinates (in units of the magnification length).

A cortical stripe pattern $\cos(k_xx+k_yy)$ is seen as:

- $k_y=0$: concentric rings at radii spaced evenly in $\ln r$, a **tunnel**;
- $k_x=0$: radial rays, a **funnel** or light rays;
- both non-zero: **spirals** (toy 14.1).

Stripes appear when excitation beats inhibition, captured by the Swift–Hohenberg equation, the standard normal form near the instability:

$$\partial_tu=r\,u-(q_0^2+\nabla^2)^2u-u^3$$

- $u$: deviation of activity from rest; $r$: excess of excitation over inhibition; $q_0$: preferred spatial frequency.

For $r<0$ noise decays; for $r>0$ stripes of wavelength $2\pi/q_0$ grow, with settled RMS amplitude 0.175, 0.365 and 0.483 at $r=0.05$, 0.2 and 0.4 (toy 14.3), against $\sqrt{2r/3}=0.183$, 0.365 and 0.516 for ideal straight stripes; the run at $r=0.4$ settles into stripes with defects. Near onset the pattern settles slowly (relaxation time about $1/(2r)$), so the toy runs to $t=800$ and flags any value that has not settled. The exponent fit in the synthesis (recurring structure 1) uses settled amplitudes only.

### Extrapolated properties (neural account)

- **[C]** **Motion down the tunnel.** A wave moving across cortex at constant speed reaches eccentricity $r(t)=r_0e^{vt/\lambda}$, so rings expand ever faster, the optic flow of rushing forward. For $\lambda=15$ mm and cortical waves at 0.1 to 0.5 m/s a ring crosses the field in 780 to 160 ms (toy 14.2). Spreading depolarisation is far slower (about 26 min to cross), so it cannot produce the rushing.
- **[C]** **Light at the end.** Cortical magnification is highest at the centre of gaze, so rising random noise looks like a bright centre that grows: its half-brightness radius grows from 23° to filling the field as noise rises sixteen-fold (toy 14.4; Blackmore & Troscianko 1989).
- **[P]** **The expansion has a shape, and the shape does not depend on the speed.** A front moving outward at constant cortical speed across the magnification factor of Horton and Hoyt (1991), $M(E)=17.3/(E+0.75)$ mm per degree, puts the bright region's angular radius at $E(t)=(E_0+0.75)e^{vt/17.3}-0.75$. Plotted against fraction of elapsed time rather than against seconds, $v$ cancels, which matters because no account times its own tunnel: reaching the first 10° takes 50.2 % of the episode and the last 10° take 2.7 %, at every cortical speed (toy 14.2). An Ellis throat approached at constant speed accelerates too, both its first and second derivatives staying positive all the way in, so acceleration by itself separates nothing. What separates them is how late the rush comes: the cortical front reaches half its final radius 84 % of the way through the episode and the throat at 99 %, so an account of watching a tunnel widen through much of the experience tells against the throat and one of a sudden opening at the end tells against the front. Falsifier: a reliably reconstructed expansion whose normalised shape departs materially from that curve. Any such reconstruction has to keep apart a widening tunnel, a rising apparent speed, a brightening light and movement toward a stationary one, which accounts routinely run together. **Derived here.**
- **[C]** **Timing.** An illustrative oxygen model gives peripheral loss at about 2 s after arrest, tunnel imagery from about 3.6 s, and loss of consciousness at about 6.4 s; with CPR the sequence can be avoided or run backwards (toy 14.5; thresholds are placeholders, so only the order of events is claimed, not the times).

### Extrapolation: the tunnel as a real physical structure (*Speculative*)

This subsection takes the hypothesis as stated and works out what it would require: it supposes the tunnel is a real structure and works out what that would mean, using established physics where it applies.

**What kind of structure.** The closest known object to a crossable tunnel is a wormhole; on section 17's full checklist it scores 8 of 18 against 10 for a view held above a horizon, but it is one of only two structures whose light grows as reported. Einstein and Rosen (1935) found a "bridge" joining two regions of a black-hole spacetime, but it pinches off too fast for anything to cross. Morris and Thorne (1988) showed that a traversable throat of radius $b$ is allowed by general relativity only if held open by "exotic" matter with negative energy density, which violates the null energy condition. Its 2D spatial slice has the metric

$$ds^2=d\rho^2+(\rho^2+b^2)\,d\theta^2$$

- **[S]** $\rho$: distance along the tunnel (zero at the throat); $\theta$: angle around it; $b$: throat radius.

**Energy needed.** The amount of exotic matter scales as $c^2b/G$: for $b=1$ m that is about $1.35\times10^{27}$ kg, roughly 0.7 Jupiter masses of negative energy. A physical spacetime wormhole of human scale at a bedside would bend light, pull on nearby objects and be detected instantly. **This version is ruled out.**

**What it would connect.** In ER = EPR (section 12) microscopic non-traversable wormholes connect entangled systems. If the tunnel were of that kind, it would connect a person's degrees of freedom with something they are entangled with, but by the no-signalling theorem (section 13) it could carry no message and no traveller. The one known way to make such a wormhole traversable, by coupling its two ends (Gao, Jafferis & Wall 2017, arXiv:1608.05687), keeps it open for less than a Planck time, limits what can cross to roughly the black hole's entropy, and is equivalent to quantum teleportation, which needs an ordinary signal between the ends (Freivogel et al. 2019, arXiv:1907.13140).

**Light, motion and timing.** In such a geometry, light from the far side reaches a viewer near the throat only within a cone that widens as the throat approaches, which gives a "light at the end" that rushes outward. Paths that nearly graze the throat wind around it, which gives spiral motion. Time near a throat can run differently from time far away. Section 15 works these out.

**The key observation: the log-polar map already is a tunnel.** The visual field minus its centre, with the metric the cortex uses ($|dz|^2/|z|^2$), is exactly a cylinder: $w=\ln z$ turns the plane into an infinitely long tube of constant circumference. The neural account therefore already contains a tunnel geometry, but in *representational* space, not physical space. The throat metric above is a cylinder with a narrowing, and it reduces to the cortical cylinder far from the throat (toy 15.1). This is the bridge from the established neural account to the proposed framework: the framework asks whether the experiential geometry has a throat that the cortical map lacks.

**Signatures that would distinguish a real structure.** A physical tunnel would show mass-energy and lensing (ruled out above). An experiential structure with its own geometry would show: ring spacing that departs from even $\ln r$ near the centre; a cap on how fast the light looms; tunnel reports from people blind from birth at the same rate as sighted people; and, only in a strong version, veridical information from the far side (section 15).

### Predictions and falsifiers (unique to the neural account)

- **[C]** Tunnel ring spacing should be even in $\ln r$, and the same geometry should appear with drugs, flicker, migraine or fainting without any threat of death.
- **[C]** People blind from birth, whose visual cortex never organised around retinotopic input, should rarely report a visual tunnel. Reports of visual-like NDEs in blind people exist but are few and disputed (Ring & Cooper 1997: of 31 blind or partly sighted people interviewed, 25 described vision-like perception, 9 of the 14 blind from birth among them, with weak independent corroboration).
- **[C]** No veridical perception of hidden targets during cardiac arrest. AWARE placed images on shelves visible only from above; of 2,060 cardiac arrests, 140 survivors were interviewed, 9 % reported near-death experiences and 2 % described seeing or hearing real events, so very few out-of-body reports could be tested against a target (Parnia et al. 2014). AWARE II showed an image on a computer and played sounds through headphones during resuscitation: of 567 in-hospital arrests, 28 survivors were interviewed and nobody identified the visual image, while 1 identified an auditory stimulus (Parnia et al. 2023).

### Evidence for

- **Peer-reviewed.** **[E]** The form-constant mathematics reproduces drug and flicker imagery in detail (Bressloff et al. 2001). A neural-field model of V1 with the log-polar map also reproduces stimulus-driven hallucinations (the MacKay effect and Billock–Tsou patterns) without needing direction-specific cortical wiring (Tamekue, Prandi & Chitour 2023, 2024). The MacKay effect comes out of the model's linear part and the Billock and Tsou funnel out of its nonlinearity, so the two are reproduced by one model but not by one mechanism.
- **Replicated.** **[E]** G-force studies show tunnel vision and brief dream-like episodes during induced loss of consciousness (Whinnery 1997). The sequence there is loss of peripheral vision, then contraction to tunnel vision, then blackout, across nearly a thousand episodes: the field closes in from the edge. That is the opposite motion to the expanding bright centre the accounts in this section describe, and the two are listed apart in the timing bullet above for that reason. Whinnery characterises no change in brightness either way; a single case study reports a G-force tunnel dimming where a near-death one stayed bright (Holden & Loseu 2015), which is one subject's words and is recorded here as such.
- **First-person report.** **[C]** The expansion itself is attested, in the one corpus that coded for it. Of 71 tunnel reports gathered from interviews, correspondence, the British SPR archives, published cases from about 1700 onward and Kenneth Ring's files, 30 described a light at the centre or end, and of those 30, 22 saw it grow larger as they moved toward it (Drab 1981). Against that, only 5 of the 71 carry any coded change of diameter at all, and 3 of those 5 ran the other way, wide then narrowing. Drab records no rate of growth, so the corpus attests that the light grew and says nothing about how. The pool was reports of unusual experiences rather than near-death accounts alone.
- **Peer-reviewed.** **[C]** Brain activity, including gamma surges, continues briefly after cardiac arrest (Borjigin et al. 2013; Parnia et al. 2023). The 2023 abstract adds the detail that matters here: despite marked cerebral ischemia, with mean regional oxygenation at 43 per cent, normal delta, theta and alpha activity emerged as long as 35 to 60 minutes into resuscitation, which its authors read as a resumption of network-level activity. So the window in which a brain could support an experience during arrest is far wider than the few seconds often assumed, and that cuts against the common claim that the reports must have formed outside the brain because the brain was flat. It is the ordinary account's strongest piece of evidence in this section, and it comes from the same study that found no veridical perception. A search for published criticism of the 2023 human study found none indexed, so the cautions this study states about it, four patients with two of them showing the surge, global hypoxia as a confound and no experience reported by anyone, are its own reading and not the literature's.
- **First-person report.** **[E]** The accounts themselves are evidence of something, and it is worth saying what. They establish that people who come close to death often have a vivid, structured experience and later describe it in a recognisable vocabulary, which no instrument in this section shows: the EEG work says activity continues, not what it was like. That is why the reports are the explanandum here rather than a nuisance. What they cannot do is settle when the experience happened, because the account is given after recovery and a memory formed at any point in the episode would be told the same way. The prospective studies exist precisely to put a time on it.

### Criticism

- NDEs are often vivid and highly structured, more than typical hypoxic confusion; critics argue a failing brain should not produce clearer experience than usual (Greyson and van Lommel take this view).
- Many NDEs occur without hypoxia (for example in fear of imminent death), which argues for a general mechanism such as disinhibition, not oxygen alone.
- Timing is hard to establish: experiences may form during loss or recovery of consciousness rather than during the arrest.
- The slowing exponent this section contributes to the synthesis is set by a parameter, as section 29's is. The Swift-Hohenberg integration grows a stripe amplitude from $u_0=10^{-3}$ at a rate $r$ to a steady value proportional to $\sqrt{r}$, so its time carries the same logarithm of the start: the fitted exponent is 0.907 from $10^{-3}$, 0.831 from $10^{-2}$ and 0.937 from $10^{-4}$. The two sections therefore report the same 0.91 because they chose the same starting amplitude, not because two independent models agree (`tools/recurring_structure.py`, **Derived here**).

### Constraint ledger

Against the [physics held fixed](#physics-held-fixed):

| Keeps | Bends | Cost of the bend |
|---|---|---|
| F1 to F6 for the neural account | The physical-tunnel extrapolation (Speculative) would need a traversable wormhole, which needs matter violating the energy conditions; carrying information faster than the outside route would also bend F2. | Matter of that kind has never been seen at the needed scale, and known traversable-wormhole constructions reduce to teleportation with no shortcut (section 15, section 17). |

### In light of the others

**What only this view says.** The near-death tunnel is the visual cortex's log-polar map drawing a stripe pattern as inhibition fails during hypoxia (the Swift-Hohenberg instability). It is the only section that ties one specific experience to one specific geometry and one physiological timeline.

**What it shares.** Section 15 uses the same cylinder far from the centre, with the coupling $\kappa$ tied to the oxygen curve of toy 14.5. In section 17 the spreading cortical front is one of only two structures whose light grows as reported. Out-of-body reports and the AWARE hidden targets are section 18's located-view problem. The stripe onset follows the same square-root law as sections 4 and 15 (see "Recurring unexplained structure"), and the logarithm of the map is the one Fechner used (section 11).

**Where it conflicts.** Section 15 on whether a throat exists at all. The speculative extension above says the closest known object is a wormhole; section 17's scores qualify that (see there).

### Toys

<!-- TOYS 14 -->
