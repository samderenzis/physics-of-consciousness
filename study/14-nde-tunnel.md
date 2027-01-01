## 14. The near-death tunnel

**Status:** the phenomenon is **Established** (many people report it, with recurring features); the neural explanation is **Contested** but has the most support; the extrapolation to a real physical tunnel in the second half of this section is **Speculative** and labelled as such throughout.

### Plain summary

Some people who come close to death, especially after cardiac arrest, later report a near-death experience (NDE): peace, leaving the body, a tunnel or dark space, a bright light, meeting deceased relatives, a life review, a boundary, and a return (Moody 1975). Bruce Greyson's 16-item NDE Scale scores most of these features; 7 or more counts as an NDE (Greyson 1983). It has no item for a tunnel. The newer NDE-C scale has one, item 19, a gateway such as a tunnel or a door (Martial et al. 2020). Prospective studies of cardiac-arrest survivors find NDEs in roughly 10 to 20 % (van Lommel et al. 2001: 18 % of 344 patients; Parnia et al. 2014, AWARE: 9 % of those interviewed). The tunnel is one of the best-known features but not the most common, and how well it crosses cultures is unsettled. In the largest prospective study 19 of the 62 patients with an NDE, 31 %, reported moving through a tunnel (van Lommel et al. 2001, Table 2). Kellehear (1996, 2008) found that "the tunnel experience was not described in most non-Western accounts", and it was told by 1 of 22 people in Japan, but by 6 of 23 in a Chinese online sample (Xue et al. 2026; section 59).

The leading physical explanation ties the tunnel to the geometry of the visual cortex. The map from the visual field to primary visual cortex is close to a complex logarithm, so simple stripes of activity on the cortex are seen as rings, rays and spirals in the visual field (Schwartz 1977; Ermentrout & Cowan 1979; Bressloff et al. 2001). When oxygen falls, inhibitory neurons are thought to fail first, so that the cortex becomes over-excitable and forms such stripes on its own, and the retina and periphery fail before the centre (tunnel vision in pilots under high G-forces; Whinnery 1997). A surge of synchronised gamma activity has been recorded in dying rats (Borjigin et al. 2013) and in two of four dying patients after ventilator withdrawal (Xu et al. 2023; the same public data set of four patients was reanalysed by Ramos et al. 2026, arXiv:2606.12600 [preprint], which reports brain-signal complexity collapsing as heart-signal complexity rose), and the AWARE II study recorded near-normal EEG activity (delta, theta and alpha) consistent with consciousness as long as 35 to 60 minutes into CPR, despite marked loss of brain oxygen (Parnia et al. 2023).

### Core formula

The complex-log map from a visual-field point $z=re^{i\phi}$ to cortex $w=x+iy$:

$$w=\ln z\quad\Longleftrightarrow\quad x=\ln r,\ \ y=\phi$$

- $r$: eccentricity (distance from the centre of gaze); $\phi$: polar angle; $x,y$: cortical coordinates (in units of the magnification length).

A cortical stripe pattern $\cos(k_xx+k_yy)$ is seen as:

- $k_y=0$: concentric rings at radii spaced evenly in $\ln r$, a **tunnel**;
- $k_x=0$: radial rays, a **funnel** or light rays;
- both non-zero: **spirals** (toy 14.1).

Stripes appear when excitation beats inhibition, captured by the Swift–Hohenberg equation, the standard normal form near the instability:

$$\partial_tu=r\ u-(q_0^2+\nabla^2)^2u-u^3$$

- $u$: deviation of activity from rest; $r$: excess of excitation over inhibition; $q_0$: preferred spatial frequency.

For $r<0$ noise decays; for $r>0$ stripes of wavelength $2\pi/q_0$ grow, with settled RMS amplitude 0.175, 0.365 and 0.483 at $r=0.05$, 0.2 and 0.4 (toy 14.3), against $\sqrt{2r/3}=0.183$, 0.365 and 0.516 for ideal straight stripes; the run at $r=0.4$ settles into stripes with defects. Near onset the pattern settles slowly (relaxation time about $\tfrac{1}{2r}$), so the toy runs to $t=800$ and flags any value that has not settled. The exponent fit in the synthesis (recurring structure 1) uses settled amplitudes only.

### Extrapolated properties (neural account)

- **[C]** **Motion down the tunnel.** A wave moving across cortex at constant speed reaches eccentricity $r(t)=r_0e^{vt/\lambda}$, so rings expand ever faster, the optic flow of rushing forward. One speed has been measured on this map. Grey blobs that healthy people see in flickering light move at 5.6 cm a second, as fast at 10 degrees from the middle as at 6 ([Pearson et al. 2016](https://doi.org/10.7554/eLife.17072), six people). At that speed a ring takes 1.3 s to go from 0.5 to 90 degrees. Those blobs went round a ring and not outward, so this is the nearest measurement and not the thing itself. Faster waves, at 0.1 to 0.5 m/s, would take 741 to 148 ms (toy 14.2), a range assumed here without a source. Spreading depolarisation is far slower (about 25 min to cross), so it cannot produce the rushing.
- **[C]** **How fine the rings are.** The one estimate found gives the brain's stripes a width of 2.4 to 3.2 mm, about 30 to 36 across the view (Bressloff et al. 2002, page 476, which names no study for the count). On the measured map each ring is then 1.15 to 1.20 times the last, with some 23 to 31 of them between 0.5 and 90 degrees, and rays would number 34 to 45 (toy 14.1). Until version 1.16.0 the pictures here used stripes about 18 mm wide, set by hand, and showed 4 rings. *Wrong if* people who draw such a tunnel at its true size draw a handful of wide rings.
- **[C]** **Light at the end.** Cortical magnification is highest at the centre of gaze, so rising random noise looks like a bright centre that grows: its half-brightness radius grows from 23° to filling the field as noise rises sixteen-fold (toy 14.4; Blackmore & Troscianko 1989). The opposite makes the same light: if the noise falls and an even glow lies behind it, the glow shows in the middle first ([section 94](94-the-quiet-side.md#94-the-quiet-side), added in version 1.17.0).
- **[P]** **The expansion has a shape, and the shape does not depend on the speed.** A front moving outward at constant cortical speed across the magnification factor of Horton and Hoyt (1991), $M(E)=17.3/(E+0.75)$ mm per degree, puts the bright region's angular radius at $E(t)=(E_0+0.75)e^{vt/17.3}-0.75$. Plotted against fraction of elapsed time rather than against seconds, $v$ cancels, which matters because no account times its own tunnel: reaching the first 10° takes 50.2 % of the episode and the last 10° take 2.7 %, at every constant cortical speed (toy 14.2).
  - **[P]** **What it leans on.** Only the magnitude of the speed cancels, and three parameters carry the result. The starting eccentricity $E_0$ has never been measured, and sweeping it from 0.1° to 2° moves the first-10° figure by 15.3 points but the half-radius by 4.9, so the half-radius is the figure to quote and the 50.2 % is not. The assumed final radius of 90° matters less, moving the half-radius by 2 points between 60° and 105°. The condition that does the work is constant speed: for $v(t)\propto t^{p}$ the cortical distance goes as $t^{p+1}$, so the half-radius fraction is $0.840^{1/(p+1)}$, which is 70.6 % for a decelerating front and 91.7 % for a strongly accelerating one. A power law is one family of speed profiles and does not exhaust them.
  - **[P]** **What separates a cortical front from a throat.** An Ellis throat approached at constant speed accelerates too, both its first and second derivatives staying positive all the way in, so acceleration by itself separates nothing. What separates them is how late the rush comes: the cortical front reaches half its final radius 84 % of the way through the episode and the throat at 99 % (both model outputs of toy 14.2, not figures from the literature; on a map measured out to 60° by Wu et al. 2012 the front's figure is 81.9 % for a final radius of 90° and 80.0 % for 60°, so quote it as 80 to 84 %), a separation that narrows to about 7 points if the front accelerates strongly, so an account of watching a tunnel widen through much of the experience tells against the throat and one of a sudden opening at the end tells against the front.
  - **[P]** **That split needs one more fact than the timing: how large the light was at the start.** The 84 % and the 99 % both take a light that begins 0.5° in radius. When both begin at the same known size the gap stays near 15 points, at 80 % against 97 % from 2°, 76 % against 92 % from 4.5° and 69 % against 83 % from 9.5°. When the starting size is unknown the test fails, because a throat that begins at 9.5° gives 83.3 % and a cortical front that begins at 0.5° gives 84.0 % (toy 14.2). The chart of toy 17.5 starts its throat at 9.5° and its front at 4.5°, which leaves about 7 points. So a report has to say how big the light was when it first appeared before its timing can be read for or against either. Every fraction here is of the interval from the front first being seen to its reaching the final radius, so an episode cut short before that has different fractions.
  - **[P]** **What is new here and what is not.** The question is not new. Blackmore and Troscianko (1989) already asked what a tunnel theory predicts regardless of speed, and answered it for Troscianko's noise account in words: if the movement comes from the expansion of the central white area then "speed is not restricted, but the overall change in the tunnel is", so the tunnel can only go from a tiny light to a fully enveloping one. That is a range rather than a shape. The curve itself is not new either. Grüsser (1995) plotted the distance of migraine zig-zags from the centre of gaze against time, found that it grows exponentially, and derived that from the cortex's magnification and a constant cortical speed. What is left as this study's own is dividing by the fraction of the episode, which removes the speed, and applying the curve to a near-death tunnel.
  - **[P]** **An older speed estimate that does not hold together.** Cowan's (1982) mapping gives the static correspondence between rings and cortical stripes, not a growth curve, and his only speed estimate, as Blackmore and Troscianko report it, is that tunnels fill the field "in about 2.5 msec, corresponding to a propagation velocity of 1 or 2 cm per sec". They note that he gave it without data or reference, and it contradicts itself, since 2.5 ms at that velocity covers tens of micrometres rather than a visual field. Cowan's own paper has not been read here (open check 55).
  - **[P]** **Falsifier:** a reliably reconstructed expansion whose normalised shape departs materially from that curve. Any such reconstruction has to keep apart a widening tunnel, a rising apparent speed, a brightening light and movement toward a stationary one, which accounts routinely run together. **Derived here.**

- **[P]** **A nearer place to test the magnification step than any near-death corpus.** The condition the shape rests on, a steady cortical speed, can be examined where the wave is scanned rather than recalled. Migraine aura is a cortical wave that makes an expanding visual percept, and Hadjikhani et al. (2001) measured its progress across occipital cortex at 3.5 ± 1.1 mm per minute, congruent with the retinotopy of the percept. That figure is an average over three subjects and five attacks, measured from the wave's point of origin in V3A, so it is extrastriate rather than measured on the V1 map this section uses, and an average across attacks says nothing about whether the speed holds steady within one. No duration check is claimed from it. Their patients' auras ran 22 to 27 and 25 to 35 minutes, the paper's "5 to 20 min" being its own generic statement rather than these attacks, and it does not report how far in eccentricity the aura finally reached, so neither figure can be set against the 11 to 20 minutes this fit gives to reach 20° or the 16 to 31 minutes to fill the field (toy 14.2). The ±1.1 is about 30 % of the figure, so what is measured is a slow and roughly steady wave, not a constant one.
  - **[P]** **What is already known.** Linking wave speed to the retinotopic map in aura is long-established work. Dahlem and Hadjikhani (2009) recover a propagation speed of about 3 mm per minute by reverse retinotopic mapping of aura symptoms, which is this section's own method applied to another percept, so agreement with it is agreement with what is already known, and the novelty here is narrower than the method: it is the curve normalised by fraction of episode elapsed.
  - **[P]** **The test.** What aura could carry is the magnification step alone, and the discriminating quantity is the shape rather than the duration: fit each subject's front eccentricity against time with three rivals and the rule fixed before any data is seen ($\ln(E+0.75)$ linear in $t$, as predicted here; $E$ linear in $t$, if the percept moves at constant angular speed; and $\ln(E+0.75)\propto t^{p+1}$ with $p$ free, so that a departure from the first can be told apart from a wave whose own speed varies), comparing them by AIC or cross-validated error, and counting a win for the model linear in $E$ in most subjects as telling against this account.
  - **[P]** **Its limits.** Three limits hold whatever it returns. The test reaches only as far in eccentricity as the published data goes: the retinotopic maps are centred at 1.5°, 3.8° and 10.3°, with one V1 time course near 20°, so a reanalysis would cover the early and middle curve and could not touch the half-radius at 84 % or the late rush. Over the range it does reach the shapes still separate, with 10° falling at 76.6 % of elapsed time under this section's prediction against 48.7 % under constant angular speed, normalising to a 20° endpoint (toy 14.2).
  - **[P]** **Data that could serve.** Time-resolved traces do exist: Lashley (1941) timed one aura at five moments, redrawn by Dahlem and Hadjikhani (2009), Grüsser (1995) had drawings every one to two minutes, and Hansen et al. (2013) digitised more than 1,000 attacks drawn by one person over 18 years. Whether that digitised set can be had is not known (open check 56). The third limit comes with them: not every aura is a steady outward front. Hansen and colleagues report auras that start at the edge and run inward, that stop early, and that vanish and reappear elsewhere. So a test may use only auras that start near the centre, and has to say how many it left out. Even a clean result would license nothing about near-death reports directly; it would show the magnification step sound and leave the application conditional. **Proposed here.**
- **[C]** **Timing.** An illustrative oxygen model gives peripheral loss at about 2 s after arrest, tunnel imagery from about 3.6 s, and loss of consciousness at about 6.4 s; with CPR the sequence can be avoided or run backwards (toy 14.5; thresholds are placeholders, so only the order of events is claimed, not the times). Measured times sit beside it: in 104 people who stopped the blood in one eye by pressing on it, side vision went after 5.0 s, all sight after 8.7 s, and sight was whole again 2.7 s after the blood returned ([Whinnery & Forster 2015](https://doi.org/10.1017/S095252381500005X), abstract read). The model has side vision going at 2.0 s, so its clock is too fast for an eye. A stopped heart may differ from both.

### Extrapolation: the tunnel as a real physical structure (*Speculative*)

This subsection takes the hypothesis as stated and works out what it would require: it supposes the tunnel is a real structure and works out what that would mean, using established physics where it applies.

**What kind of structure.** The closest known object to a crossable tunnel is a wormhole; on section 17's full checklist it scores 8 of 18 against 10 for a view held above a horizon, but it is one of only two structures whose light grows as reported. Einstein and Rosen (1935) found a "bridge" joining two regions of a black-hole spacetime, but it pinches off too fast for anything to cross. Morris and Thorne (1988) showed that a traversable throat of radius $b$ is allowed by general relativity only if held open by "exotic" matter with negative energy density, which violates the null energy condition. Its 2D spatial slice has the metric

$$ds^2=d\rho^2+(\rho^2+b^2)\ d\theta^2$$

- **[S]** $\rho$: distance along the tunnel (zero at the throat); $\theta$: angle around it; $b$: throat radius.

**Energy needed.** The amount of exotic matter scales as $c^2b/G$: for $b=1$ m that is about $1.35\times10^{27}$ kg, roughly 0.7 Jupiter masses of negative energy. A physical spacetime wormhole of human scale at a bedside would bend light, pull on nearby objects and be detected instantly. **This version is ruled out.**

**What it would connect.** In ER = EPR (section 12) microscopic non-traversable wormholes connect entangled systems. If the tunnel were of that kind, it would connect a person's degrees of freedom with something they are entangled with, but by the no-signalling theorem (section 13) it could carry no message and no traveller. The best-studied way to make such a wormhole traversable, by coupling its two ends (Gao, Jafferis & Wall 2017, arXiv:1608.05687), keeps it open for less than a Planck time, lets through a number of quanta set by the horizon's area in units of the surrounding space's curvature, far fewer than the hole's entropy, and is equivalent to quantum teleportation, which needs an ordinary signal between the ends (Freivogel et al. 2019, arXiv:1907.13140).

**Light, motion and timing.** In such a geometry, light from the far side reaches a viewer near the throat only within a cone that widens as the throat approaches, which gives a "light at the end" that rushes outward. Paths that nearly graze the throat wind around it, which gives spiral motion. Time near a throat can run differently from time far away. Section 15 works these out.

**The key observation: the log-polar map already is a tunnel.** The visual field minus its centre, with the metric the cortex uses ($|dz|^2/|z|^2$), is exactly a cylinder: $w=\ln z$ turns the plane into an infinitely long tube of constant circumference. The neural account therefore already contains a tunnel geometry, but in *representational* space, not physical space. The throat metric above is flat far from the throat, like the visual field itself, and there its log map is this same cylinder. It parts from it only near the throat, where the map runs on into a second region instead of shrinking towards a point (toy 15.1). This is the bridge from the established neural account to the proposed framework: the framework asks whether the experiential geometry has a throat that the cortical map lacks.

**Signatures that would distinguish a real structure.** A physical tunnel would show mass-energy and lensing (ruled out above). An experiential structure with its own geometry would show: ring spacing that departs from even $\ln r$ near the centre; a light that appears in a flash and then looms at a capped rate (section 15); tunnel reports from people blind from birth at the same rate as sighted people; and, only in a strong version, veridical information from the far side (section 15).

### Predictions and falsifiers (unique to the neural account)

- **[C]** Tunnel ring spacing should be even in $\ln r$, and the same geometry should appear with drugs, flicker, migraine or fainting without any threat of death.
- **[C]** People blind from birth should rarely report a visual tunnel, if seeing one needs a cortex that has learned to see. That "if" matters. In 11 adults blind from birth the centre-to-edge map of the visual cortex was still there in its wiring, much as in sighted people (Striem-Amit et al. 2015, abstract read), so a tunnel told by a blind person would not by itself count against the cortical account. Reports of visual-like NDEs in blind people exist but are few and disputed (Ring & Cooper 1997: of 31 blind or partly sighted people interviewed, 25 described vision-like perception, 9 of the 14 blind from birth among them, with weak independent corroboration).
- **[C]** No veridical perception of hidden targets during cardiac arrest. AWARE placed images on shelves visible only from above; of 2,060 cardiac arrests, 140 survivors were interviewed, 101 of them in full; 9 % of those reported near-death experiences and 2 % described seeing or hearing real events, so very few out-of-body reports could be tested against a target (Parnia et al. 2014). AWARE II showed an image on a computer and played sounds through headphones during resuscitation: of 567 in-hospital arrests, 28 survivors were interviewed and nobody identified the visual image, while 1 identified an auditory stimulus (Parnia et al. 2023).

### Evidence for

- **Peer-reviewed.** **[E]** The form-constant mathematics reproduces drug and flicker imagery in detail (Bressloff et al. 2001). A neural-field model of V1 with the log-polar map also reproduces stimulus-driven hallucinations (the MacKay effect and Billock–Tsou patterns) without needing direction-specific cortical wiring (Tamekue, Prandi & Chitour 2023, 2024). The MacKay effect comes out of the model's linear part and the Billock and Tsou funnel out of its nonlinearity, so the two are reproduced by one model but not by one mechanism.
- **Replicated.** **[E]** G-force studies show tunnel vision and brief dream-like episodes during induced loss of consciousness (Whinnery 1997). The sequence there is loss of peripheral vision, then contraction to tunnel vision, then blackout, across nearly a thousand episodes: the field closes in from the edge. That is the opposite motion to the expanding bright centre the accounts in this section describe, and the two are listed apart in the timing bullet above for that reason. Whinnery characterises no change in brightness either way; a single case study reports a G-force tunnel dimming where a near-death one stayed bright (Holden & Loseu 2015), which is one subject's words and is recorded here as such.
- **First-person report.** **[C]** The expansion itself is attested, in the one corpus that coded for it. Of 71 tunnel reports gathered from interviews, correspondence, the British SPR archives, published cases from about 1700 onward and Kenneth Ring's files, 30 described a light at the centre or end, and of those 30, 22 saw it grow larger as they moved toward it (Drab 1981). Against that, only 5 of the 71 carry any coded change of diameter at all, and 3 of those 5 ran the other way, wide then narrowing. Drab records no rate at which the light grew, but he did code how fast people felt themselves moving: Blackmore and Troscianko (1989) report 67 of his cases describing movement, 12 at a slow to moderate speed and 24 very fast, and do not break down the remaining 31. That is felt motion through the tunnel rather than the widening of the light, which later work on passive vection treats as a separate thing, and one label per report cannot show a change within an episode. So the corpus attests that the light grew, shows that coders have been willing to record rate-like variables from these narratives, and still says nothing about how the light grew. The pool was reports of unusual experiences rather than near-death accounts alone. **A count made for this study in the newest published accounts, which never asked about it, finds almost nothing either way.** Of 45 people whose descriptions were published with Lerner and colleagues' 2026 paper, 31 described a light: one said it grew, one that it pulsed, and 29 said nothing about its size. None of the eight who described both a tunnel or corridor and a light mentions a change. Silence is not a no, so this neither supports nor weakens Drab's 22 of 30. It was one machine reader working through a page-reading tool, and the total of 31 could be off by a few (**Derived here**).
- **Peer-reviewed.** **[C]** Brain activity, including gamma surges, continues briefly after cardiac arrest (Borjigin et al. 2013; Parnia et al. 2023). The 2023 abstract adds the detail that matters here: despite marked cerebral ischemia, with mean regional oxygenation at 43 per cent, normal delta, theta and alpha activity emerged as long as 35 to 60 minutes into resuscitation, which its authors read as a resumption of network-level activity. So the window in which a brain could support an experience during arrest is far wider than the few seconds often assumed, and that cuts against the common claim that the reports must have formed outside the brain because the brain was flat. It is the ordinary account's strongest piece of evidence in this section, and it comes from the same study that found no veridical perception. A search for published criticism of the 2023 study of dying patients (Xu et al.) found none indexed, so the cautions this study states about it, four patients with two of them showing the surge, global hypoxia as a confound and no experience reported by anyone, are its own reading and not the literature's.
- **First-person report.** **[E]** The accounts themselves are evidence of something, and it is worth saying what. They establish that people who come close to death often have a vivid, structured experience and later describe it in a recognisable vocabulary, which no instrument in this section shows: the EEG work says activity continues, not what it was like. That is why the reports are the explanandum here rather than a nuisance. What they cannot do is settle when the experience happened, because the account is given after recovery and a memory formed at any point in the episode would be told the same way. The prospective studies exist precisely to put a time on it.

### Criticism

- **[C]** A failing edge of sight is not seen as a black tunnel. Of 50 people losing side vision to glaucoma, none chose the picture with one (Crabb et al. 2013). So the darkness in these reports needs a brain that shows darkness, and loss of the periphery alone does not supply it (section 49).
- **[C]** The tunnel does not need a body in danger. One of 28 meditators interviewed about lights described a tunnel with lights streaming past, sitting safely in the dark (Lindahl et al. 2014; section 43). That fits the cortical account and tells against reading a tunnel as a sign of dying.
- NDEs are often vivid and highly structured, more than typical hypoxic confusion; critics argue a failing brain should not produce clearer experience than usual (Greyson and van Lommel take this view).
- Many NDEs occur without hypoxia (for example in fear of imminent death), which argues for a general mechanism such as disinhibition, not oxygen alone.
- Timing is hard to establish: experiences may form during loss or recovery of consciousness rather than during the arrest.
- **Stripes alone don't make a tunnel.** Only stripes that cross the map one way are seen as rings; crossing the other way they are rays, and slantwise they are spirals. The equation has no favourite direction, and toy 14.3's own run happened to settle into rays. So the account owes a reason why a failing brain would so often pick rings. A front moving outward from the centre (toy 14.2) or the bright centre of toy 14.4 supplies one; the stripe instability by itself does not. Healthy brains don't lean toward rings either. Of 9,700 drawings made after flickering light, 1,377 were sorted as rays and other turning shapes, 821 as rings and spirals, and 267 as spirals alone ([Grove et al. 2026](https://doi.org/10.1371/journal.pone.0343853)).
- The slowing exponent this section contributes to the synthesis is set by a parameter, as section 29's is. The Swift-Hohenberg integration grows a stripe amplitude from $u_0=10^{-3}$ at a rate $r$ to a steady value proportional to $\sqrt{r}$, so its time carries the same logarithm of the start: the fitted exponent is 0.907 from $10^{-3}$, 0.831 from $10^{-2}$ and 0.937 from $10^{-4}$. The two sections therefore report the same 0.91 because they chose the same starting amplitude, not because two independent models agree (`tools/recurring_structure.py`, **Derived here**).

### Constraint ledger

Against the [physics held fixed](about.md#physics-held-fixed):

| Keeps | Bends | Cost of the bend |
|---|---|---|
| F1 to F6 for the neural account | The physical-tunnel extrapolation (Speculative) would need a traversable wormhole, which needs matter violating the energy conditions; carrying information faster than the outside route would also bend F2. | Matter of that kind has never been seen at the needed scale, and known traversable-wormhole constructions reduce to teleportation with no shortcut (section 15, section 17). |

### In light of the others

**What only this view says.** The near-death tunnel is the visual cortex's log-polar map drawing a stripe pattern as inhibition fails during hypoxia (the Swift-Hohenberg instability). It is the only section that ties one specific experience to one specific geometry and one physiological timeline.

**What it shares.** Section 15's surface has this section's cylinder as its log map away from the throat, with the coupling $\kappa$ tied to the oxygen curve of toy 14.5. In section 17 the spreading cortical front is one of only two structures whose light grows as reported. Out-of-body reports and the AWARE hidden targets are section 18's located-view problem. The stripe onset follows the same square-root law as sections 4 and 15 (see "Recurring unexplained structure"), and the logarithm of the map is the one Fechner used (section 11).

**Where it conflicts.** Section 15 on whether a throat exists at all. The speculative extension above says the closest known object is a wormhole; section 17's scores qualify that (see there), and section 40 has since scored a throat with a flow through it higher than either.

**Added in version 1.12.0.** In the first large hidden-picture study only 0.44 of a person was placed to see a picture ([section 66](66-is-there-such-a-thing-as-death.md#66-is-there-such-a-thing-as-death)). Some who say yes to a tunnel describe a cave, a tube or no walls ([section 68](68-what-the-witnesses-say.md#68-what-the-witnesses-say)). In [section 64](64-shapes-that-must-exist.md#64-shapes-that-must-exist) the tunnel is what is left of a sense of direction, and then something is felt behind as well.

**Added in version 1.13.0.** A sign that an ordinary route makes just as often carries no news, however many people tell it. [Section 89](89-birthmarks.md#89-birthmarks-and-later-marks) asks that of the tunnel and the light, and can't tell for either, with a lean towards made on the way. [Section 88](88-question-sheet.md#88-a-question-sheet-for-the-way-there-and-back) has a question sheet that would part the brain's picture from three others.

**Added in version 1.16.0.** [Section 93](93-three-more-tunnels.md#93-three-more-tunnels) has another part of the brain do the pulling. More of its motion cells answer to outward streaming than to inward, so if all of them fire alike, what is left over is a feeling of going forward. That gives the pull and not the light. [Where each tunnel comes from](tunnel-sources.md#where-each-tunnel-comes-from) lists which numbers behind this section's four pictures were measured and which were chosen.

### Toys

| Level | File | What it shows |
|---|---|---|
| 1 | [`01_log_polar_map.py`](../toys/14_nde_tunnel/01_log_polar_map.py) | why stripes in visual cortex are seen as tunnels. |
| 2 | [`02_moving_wave_looming.py`](../toys/14_nde_tunnel/02_moving_wave_looming.py) | a travelling cortical wave is seen as rushing down a tunnel. |
| 3 | [`03_neural_field_stripes.py`](../toys/14_nde_tunnel/03_neural_field_stripes.py) | disinhibition makes the cortex form stripes on its own. |
| 4 | [`04_noise_bright_centre.py`](../toys/14_nde_tunnel/04_noise_bright_centre.py) | Blackmore's noise account of the "light at the end of the tunnel". |
| 5 | [`05_hypoxia_timeline.py`](../toys/14_nde_tunnel/05_hypoxia_timeline.py) | a timeline of tunnel vision, tunnel imagery and loss of consciousness after the heart stops (illustrative model). |

<details>
<summary><b>Level 1: <code>01_log_polar_map.py</code></b> (code, output, figure)</summary>

```python
"""Level 1 - why stripes in visual cortex are seen as tunnels.
Status: [Established] (labels as in the README's label table).

The map from the visual field to primary visual cortex (V1) is close to
complex-log: w = ln z, i.e. cortical x = ln(eccentricity), cortical y =
polar angle (Schwartz 1977). Inverting it, a pattern of stripes on the
cortex appears in the visual field as:
  * stripes along y (constant x)   -> concentric rings  (a tunnel),
  * stripes along x (constant y)   -> radial rays (a funnel / "light rays"),
  * oblique stripes                -> spirals.
These are Kluver's form constants, the geometry Ermentrout & Cowan (1979) and
Bressloff et al. (2001) used to explain drug and flicker hallucinations,
and the standard neural account of the NDE tunnel.

The top row draws a few wide stripes, so that the idea can be seen. The bottom row
draws the width that Bressloff et al. (2002, page 476) give, 2.4 to 3.2 mm of brain
surface. That is one estimate, and the paper names no study for it. Until version
1.16.0 every picture here used the wide stripes, about 18 mm, as if they were the
model's own.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag  # noqa: E402
import _brain_map as bm  # noqa: E402


def visual_field_image(kx, ky, n=400, rmin=0.02):
    """Render a cortical plane wave cos(kx x + ky y) in the visual field.

    ky must be a whole number so the pattern joins up around the polar angle.
    """
    xs = np.linspace(-1, 1, n)
    X, Y = np.meshgrid(xs, xs)
    r = np.hypot(X, Y)
    phi = np.arctan2(Y, X)
    cx, cy = np.log(np.maximum(r, rmin)), phi                 # cortical coordinates
    img = np.cos(kx * cx + ky * cy)
    img[r > 1] = np.nan
    return img


def at_the_published_width(n):
    """The same three patterns with stripes of the published width, on the measured map, out to 90 degrees."""
    xs = np.linspace(-90, 90, n)
    X, Y = np.meshgrid(xs, xs)
    e, f = np.hypot(X, Y), np.arctan2(Y, X)
    slant = round(bm.K * 4 / np.hypot(6, 4))                  # the slant of the wide spiral, 6 to 4
    for across, around in ((bm.K, 0), (0.0, bm.RAYS), (np.sqrt(bm.K ** 2 - slant ** 2), slant)):
        yield np.where(e <= 90, bm.stripes(e, f, 180 / n, across, around), np.nan)


def main(quick=False):
    n = 200 if quick else 400
    cases = [((6.0, 0), "cortical stripes along y -> rings (tunnel)"),
             ((0.0, 8), "stripes along x -> rays"),
             ((6.0, 4), "oblique stripes -> spirals")]
    fig, axes = plt.subplots(2, 3, figsize=(13, 9.4), gridspec_kw={"hspace": 0.18})
    for a_, ((kx, ky), title) in zip(axes[0], cases):
        img = visual_field_image(kx, ky, n=n)
        a_.imshow(img, cmap="gray", extent=[-1, 1, -1, 1])
        a_.set(title=title, xticks=[], yticks=[])
        rr = np.linspace(0.03, 1, 2000)
        radial = np.cos(kx * np.log(rr) + ky * 0.3)
        ang = np.linspace(-np.pi, np.pi, 4000)
        circular = np.cos(kx * np.log(0.5) + ky * ang)
        nr = np.sum(np.diff(np.sign(radial)) != 0)
        nc = np.sum(np.diff(np.sign(circular)) != 0)
        print(f"{title}: sign changes along a radius {nr}, around a circle {nc}")
    print("rings bunch toward the centre: spacing is uniform in ln r, so it shrinks as r -> 0")
    wide = 2 * np.pi * bm.A / 6
    length = bm.millimetres(0.5, 90)
    print(f"from 0.5 to 90 degrees is {length:.1f} mm of brain surface")
    for name, width in (("the wide stripes above", wide), ("published, narrowest", bm.STRIPE_LEAST),
                        ("used here", bm.STRIPE_MM), ("published, widest", bm.STRIPE_MOST)):
        print(f"  {name:24s}{width:6.2f} mm: each ring {bm.ring_ratio(width):.2f} times the last, "
              f"{length / width:4.1f} rings, or {2 * np.pi * bm.A / width:4.1f} rays")
    for a_, img, title in zip(axes[1], at_the_published_width(400 if quick else 1000), ("rings", "rays", "spirals")):
        a_.imshow(img, cmap="gray", extent=[-1, 1, -1, 1])
        a_.set(title=f"{title}, with stripes {bm.STRIPE_MM} mm wide", xticks=[], yticks=[])
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
```

Output of `python run_toys.py 14/01 -v`:

```text
cortical stripes along y -> rings (tunnel): sign changes along a radius 7, around a circle 0
stripes along x -> rays: sign changes along a radius 0, around a circle 16
oblique stripes -> spirals: sign changes along a radius 6, around a circle 8
rings bunch toward the centre: spacing is uniform in ln r, so it shrinks as r -> 0
from 0.5 to 90 degrees is 74.1 mm of brain surface
  the wide stripes above   18.12 mm: each ring 2.85 times the last,  4.1 rings, or  6.0 rays
  published, narrowest      2.40 mm: each ring 1.15 times the last, 30.9 rings, or 45.3 rays
  used here                 2.67 mm: each ring 1.17 times the last, 27.8 rings, or 40.7 rays
  published, widest         3.20 mm: each ring 1.20 times the last, 23.2 rings, or 34.0 rays
```

![why stripes in visual cortex are seen as tunnels](../figures/14_nde_tunnel/01_log_polar_map.png)

*Limits:* Mathematical map only; does not model cortical activity. The width of the stripes is one published estimate, whose paper names no study for it.

</details>

<details>
<summary><b>Level 2: <code>02_moving_wave_looming.py</code></b> (code, output, figure)</summary>

```python
"""Level 2 - a travelling cortical wave is seen as rushing down a tunnel.
Status: [Contested] (labels as in the README's label table).

On the measured map of Horton and Hoyt (1991), M(E) = 17.3/(E + 0.75) mm of
brain surface per degree, a front moving outward at constant speed v gives

    E(t) = (E0 + 0.75) exp(v t / 17.3) - 0.75

Rings born at the centre therefore expand ever faster, the optic flow of
moving forward through a tube. The toy computes ring radii, apparent speed and
the time a ring takes to cross the field. One speed has been measured on this
map: grey blobs that healthy people see in flickering light move at 5.6 cm a
second, the same at 6, 8 and 10 degrees from the middle (Pearson et al. 2016,
six people). They went round a ring and not outward, so it is the nearest
measurement and not the thing itself. Travelling waves of 0.1 to 0.5 m/s are
set beside it, a range taken here without a source. Spreading depolarisation is
far slower, mm per minute.

The second half of the toy asks what survives when the speed is unknown,
which is the usual case: no account times its own tunnel. The *shape* of that expansion, plotted against fraction of elapsed time
rather than against seconds, does not depend on v at all. The cortical speed
cancels. That matters because it is the one prediction here that a report
can be tested against without a stopwatch.

A geometric approach is set beside it. For an Ellis throat of radius b0 seen
from proper radial distance s, the throat subtends arctan(b0/s), and an
observer closing at constant speed also sees an accelerating expansion:
d(alpha)/dt and its second derivative are both positive all the way in. So
acceleration alone separates nothing. What separates them is how late the
rush comes, and on that the two differ sharply.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag  # noqa: E402
import _brain_map as bm  # noqa: E402

# Horton and Hoyt (1991): linear cortical magnification, mm of V1 per degree
HH_A, HH_E2 = bm.A, bm.E2
BLOBS = 56.0                    # mm/s, the measured speed of flicker's grey blobs (Pearson et al. 2016)
E_START, E_EDGE = 0.5, 90.0     # degrees, matching the panel on the left


def eccentricity(t, v, e0=E_START):
    """Eccentricity of an outward front at constant cortical speed v (mm/s)."""
    return (e0 + HH_E2) * np.exp(v * t / HH_A) - HH_E2


def crossing_time(v, e0=E_START, e1=E_EDGE):
    """Seconds for that front to go from e0 to e1."""
    return HH_A / v * np.log((e1 + HH_E2) / (e0 + HH_E2))


def time_fraction(e, e0=E_START, e1=E_EDGE):
    """Share of the whole crossing already spent on reaching eccentricity e.

    The speed cancels, so this is a property of the magnification law alone.
    """
    return np.log((e + HH_E2) / (e0 + HH_E2)) / np.log((e1 + HH_E2) / (e0 + HH_E2))


def throat_angle(s, b0=1.0):
    """Angular radius of an Ellis throat of radius b0 at proper distance s."""
    return np.degrees(np.arctan2(b0, s))


def scale_free_block():
    """What the shape of the expansion says when the speed is unknown."""
    first_ten = time_fraction(10.0)
    last_ten = 1.0 - time_fraction(80.0)
    print()
    print("Shape of the expansion, with the cortical speed unknown:")
    print(f"  reaching the first 10 deg takes {100 * first_ten:.1f} % of the whole crossing")
    print(f"  the last 10 deg take {100 * last_ten:.1f} %")
    for v in (2.0, 5.0, 12.0):
        print(f"    at v = {v:4.1f} mm/s the crossing is {crossing_time(v):6.2f} s, "
              f"and those shares are unchanged")
    print("  the speed cancels: the shape is a property of the magnification law")
    return first_ten, last_ten


# other published magnification fits, to see whether the shape depends on the law
OTHER_LAWS = [
    ("Schira 2007, 19.2/(E+0.77)", "log", (0.77,)),
    ("Duncan & Boynton 2003, 9.81 E^-0.83", "power", (0.83,)),
]


def frac_log(e, e2, e0=E_START, e1=E_EDGE):
    """Share of the crossing spent reaching e, for M = a/(E+e2).

    The leading constant cancels in the ratio, so it is not an argument: only the
    offset e2 shapes the curve.
    """
    return np.log((e + e2) / (e0 + e2)) / np.log((e1 + e2) / (e0 + e2))


def frac_power(e, b, e0=E_START, e1=E_EDGE):
    """The same, for M = a E^-b, where x grows as E^(1-b) and so E as t^(1/(1-b))."""
    q = 1.0 - b
    return (e ** q - e0 ** q) / (e1 ** q - e0 ** q)


def robustness_block():
    """Does the shape survive a change of magnification law?"""
    print()
    print("The same shape under other published magnification fits:")
    print(f"  {'law':<38}{'first 10 deg':>14}{'last 10 deg':>13}{'half radius at':>16}")
    rows = [("Horton & Hoyt 1991, 17.3/(E+0.75)", "log", (HH_E2,))] + OTHER_LAWS
    out = []
    for label, kind, args in rows:
        f = frac_log if kind == "log" else frac_power
        first, last, half = f(10.0, *args), 1 - f(80.0, *args), f(E_EDGE / 2, *args)
        out.append((label, kind, args, half))
        print(f"  {label:<38}{100*first:13.1f}%{100*last:12.1f}%{100*half:15.1f}%")
    print("  a power law and two log forms give the same long slow start and late rush,")
    print("  so the prediction does not rest on any one fit")
    return out


def sensitivity_block(half_const):
    """What the shape rests on: three parameters, swept. half_const is the
    constant-speed half-radius fraction computed above, so the closed form
    below is checked against this run rather than against a quoted number."""
    print()
    print("What the shape rests on. Two of the three parameters are assumptions:")
    print()
    print("  (a) the starting eccentricity E0, which nobody has measured")
    print(f"      {'E0 (deg)':<12}{'first 10 deg':>14}{'half radius at':>17}")
    e0_first, e0_half = [], []
    for e0 in (0.1, 0.25, 0.5, 0.75, 1.0, 1.5, 2.0):
        first, half = time_fraction(10.0, e0=e0), time_fraction(E_EDGE / 2, e0=e0)
        e0_first.append(first); e0_half.append(half)
        mark = "   <- used here" if e0 == E_START else ""
        print(f"      {e0:<12.2f}{100*first:13.1f}%{100*half:16.1f}%{mark}")
    print(f"      the first-10 deg figure moves {100*(max(e0_first)-min(e0_first)):.1f} points across that range "
          f"and the half-radius {100*(max(e0_half)-min(e0_half)):.1f}")
    print("      so the half-radius is the figure to quote and the first-10 deg figure is not")
    print()
    print("  (b) the final radius, taken as 90 deg here")
    print(f"      {'E_edge (deg)':<12}{'first 10 deg':>14}{'half radius at':>17}")
    for e1 in (60.0, 75.0, 90.0, 105.0):
        print(f"      {e1:<12.0f}{100*time_fraction(10.0, e1=e1):13.1f}%"
              f"{100*time_fraction(e1 / 2, e1=e1):16.1f}%")
    print("      the half-radius barely moves; the first-10 deg figure moves with it too")
    print()
    print("  (c) a CONSTANT cortical speed, which is the condition the whole result rests on.")
    print("      Only the magnitude of the speed cancels. If the front moves as v(t) ~ t^p the")
    print("      cortical distance goes as t^(p+1), so the half-radius fraction is")
    print(f"      {half_const:.3f} ^ (1/(p+1)), which needs no code to check:")
    print(f"      {'v(t)':<22}{'p':>5}{'half radius at':>17}")
    for pp, lab in ((-0.5, "decelerating"), (0.0, "constant"), (0.5, "accelerating"),
                    (1.0, "strongly accelerating")):
        print(f"      {lab:<22}{pp:5.1f}{100 * half_const ** (1.0 / (pp + 1.0)):16.1f}%")
    print("      a strongly accelerating front reaches 91.7 %, which is most of the way to the")
    print("      throat's figure, so the discrimination weakens as the front accelerates.")
    print("      A power law in time is one family and does not exhaust the possibilities: a")
    print("      front that starts fast and stalls would behave differently again.")
    print()
    print("  Every fraction above is of the interval from the front first being seen to its")
    print("  reaching the final radius. An episode cut short by loss of consciousness ends")
    print("  before 100 %, and its fractions are not these.")


def aura_block():
    """The one measured cortical wave that makes an expanding visual percept.
    Hadjikhani et al. (2001), read in full: three subjects, five attacks."""
    print()
    print("A measured cortical wave, for scale (migraine aura, Hadjikhani 2001):")
    print("  Their figure is an AVERAGE velocity of 3.5 +/- 1.1 mm/min, measured along the")
    print("  cortical surface from its point of origin in V3A, over three subjects and five")
    print("  attacks. It is extrastriate in origin, not measured on the V1 map this section")
    print("  uses, and an average over attacks is not a within-episode constancy measurement.")
    print()
    e_obs = 20.0        # the furthest eccentricity their published time courses reach
    span20 = HH_A * np.log((e_obs + HH_E2) / (E_START + HH_E2))
    span90 = HH_A * np.log((E_EDGE + HH_E2) / (E_START + HH_E2))
    print(f"  On the V1 fit, {E_START} to {e_obs} deg spans {span20:.1f} mm of cortex and "
          f"{E_START} to {E_EDGE} deg spans {span90:.1f} mm.")
    print(f"  At 2.4 to 4.6 mm/min that is {span20/4.6:.0f} to {span20/2.4:.0f} min to reach "
          f"{e_obs} deg, and {span90/4.6:.0f} to {span90/2.4:.0f} min to fill the field.")
    print("  Their three patients' auras ran 22 to 27 min and 25 to 35 min. The paper's 5 to")
    print("  20 min is its own generic statement about auras, not these attacks. And it does")
    print("  not report how far in eccentricity the aura finally reached, so the durations")
    print("  cannot be set against either figure above: the comparison that an earlier version")
    print("  of this toy drew, between a time to fill the field and a 5-to-20-min aura, was")
    print("  wrong in both halves. No plausibility check is claimed here.")
    print()
    print("  What their published data does reach is modest. The retinotopic maps are centred")
    print(f"  at 1.5, 3.8 and 10.3 deg, with one V1 time course at about {e_obs:.0f} deg, so a")
    print("  reanalysis would cover the early and middle curve and could not touch the half-")
    print(f"  radius at {100 * time_fraction(E_EDGE / 2):.0f} % or the late rush.")
    print()
    print("  Over the range it does reach, the shapes still separate. Normalising to an")
    print(f"  endpoint of {e_obs:.0f} deg rather than {E_EDGE:.0f}:")
    f_log = np.log((10.0 + HH_E2) / (E_START + HH_E2)) / np.log((e_obs + HH_E2) / (E_START + HH_E2))
    f_lin = (10.0 - E_START) / (e_obs - E_START)
    print(f"    ln(E + {HH_E2}) linear in t puts 10 deg at {100*f_log:.1f} % of elapsed time")
    print(f"    E linear in t          puts 10 deg at {100*f_lin:.1f} %")
    print(f"    a separation of {100*(f_log - f_lin):.1f} points, which a handful of traces could tell apart")
    print()
    print("  The discriminating quantity is the shape, not the duration. Three rivals, to be fit")
    print("  to each subject's front eccentricity against time, with the rule fixed beforehand:")
    print("    M1  ln(E + 0.75) linear in t          this section's prediction")
    print("    M2  E linear in t                     the percept at constant angular speed")
    print("    M3  ln(E + 0.75) ~ t^(p+1), p free    a wave whose own speed varies")
    print("  Compare by AIC or cross-validated error. M2 winning in most subjects tells against")
    print("  this account; M3 is there so that a failure of M1 can be told apart from a varying")
    print("  speed rather than confounded with it.")


def half_radius_block():
    """How late each candidate reaches half its final angular radius."""
    frac = np.linspace(0.0, 1.0, 4001)

    # cortical: eccentricity against fraction of elapsed time
    e_cort = (E_START + HH_E2) * ((E_EDGE + HH_E2) / (E_START + HH_E2)) ** frac - HH_E2
    y_cort = e_cort / E_EDGE

    # Ellis throat: same angular span, constant closing speed, own total time
    b0 = 1.0
    s_start = b0 / np.tan(np.radians(E_START))
    s_end = b0 / np.tan(np.radians(E_EDGE))
    y_worm = throat_angle(s_start + (s_end - s_start) * frac, b0) / E_EDGE

    half_c = frac[np.argmin(np.abs(y_cort - 0.5))]
    half_w = frac[np.argmin(np.abs(y_worm - 0.5))]
    gap = np.max(np.abs(y_cort - y_worm))
    print()
    print("Both candidates accelerate, so acceleration separates nothing:")
    print(f"  the cortical front reaches half its final radius at {100 * half_c:.1f} % of the way through")
    print(f"  the Ellis throat reaches half its final radius at {100 * half_w:.1f} %")
    print(f"  the normalised curves differ by at most {gap:.2f} of the final radius")
    print("  so a report of watching a tunnel widen over much of the episode favours the")
    print("  cortical front, and one of a sudden opening at the end favours the throat")
    return frac, y_cort, y_worm, half_c, half_w


def half_throat(e0):
    """Share of a constant-speed approach spent before the throat fills 45 degrees.

    The throat subtends arctan(b0/s), so it starts at s = b0/tan(e0), ends at s = 0 and
    passes 45 degrees at s = b0. The share is then 1 - tan(e0), with no free parameter.
    """
    return 1.0 - np.tan(np.radians(e0))


def starting_size_block():
    """The same half-radius test when the light is not a point to begin with."""
    print()
    print("How much of that split is the assumed starting size:")
    print(f"  {'light starts at':<18}{'cortical front':>16}{'throat':>10}{'gap':>8}")
    rows = {}
    for e0 in (0.5, 2.0, 4.5, 9.5):
        c, w = time_fraction(E_EDGE / 2, e0=e0), half_throat(e0)
        rows[e0] = (c, w)
        print(f"  {e0:4.1f} deg{'':<10}{100 * c:14.1f} %{100 * w:8.1f} %{100 * (w - c):8.1f}")
    print("  with the same starting size known for both, the gap stays near 15 points")
    throat, front = rows[9.5][1], rows[0.5][0]
    print(f"  but a throat that starts at 9.5 deg gives {100 * throat:.1f} %, and a cortical front")
    print(f"  that starts at 0.5 deg gives {100 * front:.1f} %, so without the starting size the")
    print("  two cannot be told apart")
    chart = rows[9.5][1] - rows[4.5][0]
    print("  toy 17.5's chart starts its throat at 9.5 deg and its front at 4.5, which leaves")
    print(f"  {100 * chart:.1f} points between them")
    assert abs(throat - front) < 0.02, "the overlap the prose warns about has to be there"
    return rows


def main(quick=False):
    fig, (ax, bx) = plt.subplots(1, 2, figsize=(11.6, 4.2))
    for v, whose in ((BLOBS, "measured, in flicker"), (100.0, "assumed"), (300.0, "assumed"), (500.0, "assumed")):
        T = crossing_time(v)
        t = np.linspace(0, T, 300)
        r = eccentricity(t, v)
        speed = np.gradient(r, t)
        print(f"cortical speed {v / 1000:.3g} m/s ({whose}): ring crosses 0.5 -> 90 deg in {T*1000:.0f} ms; "
              f"apparent speed rises from {speed[0]:.0f} to {speed[-1]:.0f} deg/s")
        ax.plot(t * 1000, r, label=f"v = {v / 1000:.3g} m/s, {whose}", lw=2.4 if v == BLOBS else 1.3)
    print(f"spreading depolarisation (~3 mm/min): crossing takes {crossing_time(3.0):.0f} min")
    ax.set(xlabel="time (ms)", ylabel="ring eccentricity (deg)", title="Constant cortical speed = accelerating tunnel")
    ax.legend(fontsize=8, loc="upper right", bbox_to_anchor=(0.98, 0.99))

    first_ten, last_ten = scale_free_block()
    laws = robustness_block()
    frac, y_cort, y_worm, half_c, half_w = half_radius_block()
    assert abs(half_w - half_throat(E_START)) < 1e-3, "the closed form must match the curve"
    starting_size_block()
    sensitivity_block(half_c)
    aura_block()

    bx.plot(frac, y_cort, lw=2, color="#2b6cb0", label="cortical front (any speed)")
    bx.plot(frac, y_worm, lw=2, color="#c05621", ls="--", label="Ellis throat, constant closing speed")
    q = 1.0 - OTHER_LAWS[1][2][0]
    e_pow = (E_START**q + (E_EDGE**q - E_START**q) * frac) ** (1.0 / q)
    bx.plot(frac, e_pow / E_EDGE, lw=1.2, color="#2b6cb0", alpha=0.45, ls=":",
            label="cortical, Duncan & Boynton fit")
    bx.axhline(0.5, color="0.6", lw=0.8)
    for x, c in ((half_c, "#2b6cb0"), (half_w, "#c05621")):
        bx.plot([x], [0.5], "o", ms=5, color=c, zorder=3)
    bx.annotate(f"half radius at {100*half_c:.0f} %", xy=(half_c, 0.5), xytext=(-104, 24),
                textcoords="offset points", fontsize=8, color="#2b6cb0",
                arrowprops=dict(arrowstyle="-", lw=0.6, color="#2b6cb0"))
    bx.annotate(f"and at {100*half_w:.0f} %", xy=(half_w, 0.5), xytext=(-58, -30),
                textcoords="offset points", fontsize=8, color="#742a2a",
                arrowprops=dict(arrowstyle="-", lw=0.6, color="#c05621"))
    bx.set(xlabel="fraction of the episode elapsed", ylabel="angular radius / final radius",
           title="Shape, with the speed divided out", xlim=(0, 1), ylim=(0, 1.02))
    bx.legend(loc="upper left", fontsize=8)
    bx.grid(alpha=0.3)

    fig.tight_layout()
    savefig(fig, __file__)
    print()
    print(f"[figure] the shape is speed-free: the first 10 deg take {100*first_ten:.1f} % of the")
    print(f"         episode and the last 10 deg {100*last_ten:.1f} %, at every CONSTANT cortical")
    print("         speed; only the magnitude cancels, and the half-radius is the figure to quote")


if __name__ == "__main__":
    main(quick=quick_flag())
```

Output of `python run_toys.py 14/02 -v`:

```text
cortical speed 0.056 m/s (measured, in flicker): ring crosses 0.5 -> 90 deg in 1324 ms; apparent speed rises from 4 to 292 deg/s
cortical speed 0.1 m/s (assumed): ring crosses 0.5 -> 90 deg in 741 ms; apparent speed rises from 7 to 521 deg/s
cortical speed 0.3 m/s (assumed): ring crosses 0.5 -> 90 deg in 247 ms; apparent speed rises from 22 to 1562 deg/s
cortical speed 0.5 m/s (assumed): ring crosses 0.5 -> 90 deg in 148 ms; apparent speed rises from 36 to 2604 deg/s
spreading depolarisation (~3 mm/min): crossing takes 25 min

Shape of the expansion, with the cortical speed unknown:
  reaching the first 10 deg takes 50.2 % of the whole crossing
  the last 10 deg take 2.7 %
    at v =  2.0 mm/s the crossing is  37.06 s, and those shares are unchanged
    at v =  5.0 mm/s the crossing is  14.83 s, and those shares are unchanged
    at v = 12.0 mm/s the crossing is   6.18 s, and those shares are unchanged
  the speed cancels: the shape is a property of the magnification law

The same shape under other published magnification fits:
  law                                     first 10 deg  last 10 deg  half radius at
  Horton & Hoyt 1991, 17.3/(E+0.75)              50.2%         2.7%           84.0%
  Schira 2007, 19.2/(E+0.77)                     50.1%         2.7%           84.0%
  Duncan & Boynton 2003, 9.81 E^-0.83            46.8%         3.4%           81.0%
  a power law and two log forms give the same long slow start and late rush,
  so the prediction does not rest on any one fit

Both candidates accelerate, so acceleration separates nothing:
  the cortical front reaches half its final radius at 84.0 % of the way through
  the Ellis throat reaches half its final radius at 99.1 %
  the normalised curves differ by at most 0.70 of the final radius
  so a report of watching a tunnel widen over much of the episode favours the
  cortical front, and one of a sudden opening at the end favours the throat

How much of that split is the assumed starting size:
  light starts at     cortical front    throat     gap
   0.5 deg                    84.0 %    99.1 %    15.1
   2.0 deg                    80.4 %    96.5 %    16.1
   4.5 deg                    76.0 %    92.1 %    16.2
   9.5 deg                    68.6 %    83.3 %    14.7
  with the same starting size known for both, the gap stays near 15 points
  but a throat that starts at 9.5 deg gives 83.3 %, and a cortical front
  that starts at 0.5 deg gives 84.0 %, so without the starting size the
  two cannot be told apart
  toy 17.5's chart starts its throat at 9.5 deg and its front at 4.5, which leaves
  7.3 points between them

What the shape rests on. Two of the three parameters are assumptions:

  (a) the starting eccentricity E0, which nobody has measured
      E0 (deg)      first 10 deg   half radius at
      0.10                 54.3%            85.3%
      0.25                 52.7%            84.8%
      0.50                 50.2%            84.0%   <- used here
      0.75                 48.0%            83.3%
      1.00                 46.0%            82.7%
      1.50                 42.3%            81.5%
      2.00                 39.0%            80.4%
      the first-10 deg figure moves 15.3 points across that range and the half-radius 4.9
      so the half-radius is the figure to quote and the first-10 deg figure is not

  (b) the final radius, taken as 90 deg here
      E_edge (deg)  first 10 deg   half radius at
      60                   55.4%            82.5%
      75                   52.4%            83.4%
      90                   50.2%            84.0%
      105                  48.5%            84.5%
      the half-radius barely moves; the first-10 deg figure moves with it too

  (c) a CONSTANT cortical speed, which is the condition the whole result rests on.
      Only the magnitude of the speed cancels. If the front moves as v(t) ~ t^p the
      cortical distance goes as t^(p+1), so the half-radius fraction is
      0.840 ^ (1/(p+1)), which needs no code to check:
      v(t)                      p   half radius at
      decelerating           -0.5            70.6%
      constant                0.0            84.0%
      accelerating            0.5            89.0%
      strongly accelerating   1.0            91.7%
      a strongly accelerating front reaches 91.7 %, which is most of the way to the
      throat's figure, so the discrimination weakens as the front accelerates.
      A power law in time is one family and does not exhaust the possibilities: a
      front that starts fast and stalls would behave differently again.

  Every fraction above is of the interval from the front first being seen to its
  reaching the final radius. An episode cut short by loss of consciousness ends
  before 100 %, and its fractions are not these.

A measured cortical wave, for scale (migraine aura, Hadjikhani 2001):
  Their figure is an AVERAGE velocity of 3.5 +/- 1.1 mm/min, measured along the
  cortical surface from its point of origin in V3A, over three subjects and five
  attacks. It is extrastriate in origin, not measured on the V1 map this section
  uses, and an average over attacks is not a within-episode constancy measurement.

  On the V1 fit, 0.5 to 20.0 deg spans 48.6 mm of cortex and 0.5 to 90.0 deg spans 74.1 mm.
  At 2.4 to 4.6 mm/min that is 11 to 20 min to reach 20.0 deg, and 16 to 31 min to fill the field.
  Their three patients' auras ran 22 to 27 min and 25 to 35 min. The paper's 5 to
  20 min is its own generic statement about auras, not these attacks. And it does
  not report how far in eccentricity the aura finally reached, so the durations
  cannot be set against either figure above: the comparison that an earlier version
  of this toy drew, between a time to fill the field and a 5-to-20-min aura, was
  wrong in both halves. No plausibility check is claimed here.

  What their published data does reach is modest. The retinotopic maps are centred
  at 1.5, 3.8 and 10.3 deg, with one V1 time course at about 20 deg, so a
  reanalysis would cover the early and middle curve and could not touch the half-
  radius at 84 % or the late rush.

  Over the range it does reach, the shapes still separate. Normalising to an
  endpoint of 20 deg rather than 90:
    ln(E + 0.75) linear in t puts 10 deg at 76.6 % of elapsed time
    E linear in t          puts 10 deg at 48.7 %
    a separation of 27.9 points, which a handful of traces could tell apart

  The discriminating quantity is the shape, not the duration. Three rivals, to be fit
  to each subject's front eccentricity against time, with the rule fixed beforehand:
    M1  ln(E + 0.75) linear in t          this section's prediction
    M2  E linear in t                     the percept at constant angular speed
    M3  ln(E + 0.75) ~ t^(p+1), p free    a wave whose own speed varies
  Compare by AIC or cross-validated error. M2 winning in most subjects tells against
  this account; M3 is there so that a failure of M1 can be told apart from a varying
  speed rather than confounded with it.

[figure] the shape is speed-free: the first 10 deg take 50.2 % of the
         episode and the last 10 deg 2.7 %, at every CONSTANT cortical
         speed; only the magnitude cancels, and the half-radius is the figure to quote
```

![a travelling cortical wave is seen as rushing down a tunnel](../figures/14_nde_tunnel/02_moving_wave_looming.png)

*Limits:* Prescribed travelling wave; no neural dynamics. Both panels use the Horton and Hoyt (1991) factor. The one measured speed is for blobs going round a ring, not outward, in six people. The speed-free shape holds only for that magnification law, a constant cortical speed and the stated start and end eccentricities; it is not independent of them. The Ellis curve is one approach, at constant proper speed over the same angular span, and no ray tracing or illumination model stands behind it: it is a geometric boundary, not a rendered bright disc. Disinhibition is taken to read as brightness, which is an assumption about perception and not a result. The toy now prints the same shape under two later fits, Schira (2007) and Duncan and Boynton (2003), the second a power law rather than a log form, and the first ten degrees take 50.2, 50.1 and 46.8 per cent of the episode under the three: the shape does not rest on one fit, though the exact figures do. Horton and Hoyt's human constants are themselves macaque values scaled by an area ratio, from imaging of three patients with field defects, and the paper has not been read here.

</details>

<details>
<summary><b>Level 3: <code>03_neural_field_stripes.py</code></b> (code, output, figure)</summary>

```python
"""Level 3 - disinhibition makes the cortex form stripes on its own.
Status: [Contested] (labels as in the README's label table).

Pattern formation in a sheet of excitatory/inhibitory neurons (Ermentrout &
Cowan 1979) is captured by the Swift-Hohenberg equation, the standard
normal form near the instability,
    du/dt = r u - (q0^2 + Laplacian)^2 u - u^3,
where r measures how far excitation exceeds inhibition. For r < 0 noise
dies away; for r > 0 stripes with wavelength 2 pi / q0 grow. Hypoxia is
thought to silence inhibitory interneurons first, pushing r up. The toy
integrates the equation on a periodic cortical patch (spectral method),
reports the settled pattern amplitude (RMS) and wavelength versus r, against
the steady-state stripe value sqrt(2 r / 3), and maps the final pattern into
the visual field with the log-polar map. The equation has no preferred
direction, so whether the stripes are seen as rings, rays or spirals is left to
chance; with this seed they come out as rays, not as a tunnel. Near onset the pattern settles
slowly (relaxation time about 1/(2r)), so the run is long enough for r = 0.05
to settle; a value that has not settled is printed as transient.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, rng, savefig, quick_flag  # noqa: E402


def swift_hohenberg(r, gen, n=64, L=8 * np.pi, q0=1.0, steps=1500, dt=0.1):
    """Integrate to time steps * dt; return (u, RMS amplitude, wavelength, settled).

    The field is kept real at every step: otherwise round-off in the imaginary
    part grows at rate r with nothing to stop it. "settled" means the RMS
    amplitude changed by less than 0.5 % over the last fifth of the run.
    """
    k = 2 * np.pi * np.fft.fftfreq(n, d=L / n)
    KX, KY = np.meshgrid(k, k)
    K2 = KX**2 + KY**2
    lin = r - (q0**2 - K2)**2
    u = 0.01 * gen.normal(size=(n, n))
    check = int(0.8 * steps)
    amp_check = None
    for s in range(steps):
        uh = (np.fft.fft2(u) + dt * np.fft.fft2(-u**3)) / (1 - dt * lin)
        u = np.real(np.fft.ifft2(uh))
        if s == check:
            amp_check = np.sqrt(np.mean(u**2))
    amp = np.sqrt(np.mean(u**2))
    settled = amp_check is not None and abs(amp - amp_check) <= 0.005 * max(amp, 1e-12)
    P = np.abs(np.fft.fft2(u))**2
    P[0, 0] = 0
    i = np.unravel_index(np.argmax(P), P.shape)
    q = np.hypot(KX[i], KY[i])
    return u, amp, (2 * np.pi / q if q > 0 else np.inf), settled


def to_visual_field(u, n_out=300):
    n = u.shape[0]
    xs = np.linspace(-1, 1, n_out)
    X, Y = np.meshgrid(xs, xs)
    r = np.maximum(np.hypot(X, Y), 1e-3)
    cx = (np.log(r) - np.log(1e-3)) / (-np.log(1e-3)) * (n - 1)
    cy = (np.arctan2(Y, X) + np.pi) / (2 * np.pi) * (n - 1)
    img = u[cy.astype(int) % n, cx.astype(int) % n]
    img[np.hypot(X, Y) > 1] = np.nan
    return img


def main(quick=False):
    gen = rng(103)
    rs = [-0.2, -0.05, 0.05, 0.2, 0.4]
    # the relaxation time near onset is about 1/(2r), and growth from small noise
    # takes several times longer, so r = 0.05 needs t of about 600 to settle
    steps = 2000 if quick else 8000
    keep = None
    for r in rs:
        u, amp, wl, settled = swift_hohenberg(r, gen, steps=steps if r > 0 else 1000)
        theory = f", steady-state stripe RMS sqrt(2r/3) = {np.sqrt(2 * r / 3):.3f}" if r > 0 else ""
        state = ("decays to zero" if r < 0 else "settled" if settled
                 else "NOT settled (transient value)")
        print(f"excitability r = {r:+.2f}: pattern amplitude {amp:.3f} ({state}), wavelength {wl:.2f} "
              f"(2 pi / q0 = {2*np.pi:.2f}){theory}")
        if r == 0.2:
            keep = u
    fig, ax = plt.subplots(1, 2, figsize=(10, 4.5))
    ax[0].imshow(keep, cmap="gray")
    ax[0].set(title="cortex, r = 0.2", xticks=[], yticks=[])
    ax[1].imshow(to_visual_field(keep), cmap="gray", extent=[-1, 1, -1, 1])
    ax[1].set(title="same pattern seen in the visual field", xticks=[], yticks=[])
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
```

Output of `python run_toys.py 14/03 -v`:

```text
excitability r = -0.20: pattern amplitude 0.000 (decays to zero), wavelength 6.10 (2 pi / q0 = 6.28)
excitability r = -0.05: pattern amplitude 0.000 (decays to zero), wavelength 6.28 (2 pi / q0 = 6.28)
excitability r = +0.05: pattern amplitude 0.175 (settled), wavelength 6.10 (2 pi / q0 = 6.28), steady-state stripe RMS sqrt(2r/3) = 0.183
excitability r = +0.20: pattern amplitude 0.365 (settled), wavelength 6.28 (2 pi / q0 = 6.28), steady-state stripe RMS sqrt(2r/3) = 0.365
excitability r = +0.40: pattern amplitude 0.483 (settled), wavelength 6.28 (2 pi / q0 = 6.28), steady-state stripe RMS sqrt(2r/3) = 0.516
```

![disinhibition makes the cortex form stripes on its own](../figures/14_nde_tunnel/03_neural_field_stripes.png)

*Limits:* Swift-Hohenberg normal form, not a full excitatory-inhibitory model; parameters chosen to form stripes; one 64 x 64 patch, so defects lower the RMS below the ideal-stripe value.

</details>

<details>
<summary><b>Level 4: <code>04_noise_bright_centre.py</code></b> (code, output, figure)</summary>

```python
"""Level 4 - Blackmore's noise account of the "light at the end of the tunnel".
Status: [Contested] (labels as in the README's label table).

Blackmore & Troscianko (1989) argued that if random neural noise in visual
cortex rises (as in hypoxia or disinhibition), the cortical magnification
of the fovea makes it look like a bright centre fading into a dark rim.
Cortical magnification M(r) ~ 1 / (r + r0) means a uniform density of active
spots on the cortex maps to a visual-field density ~ M(r)^2. The toy drops
random active spots on a cortical sheet, maps them to the visual field,
and measures the brightness profile and the radius of the "bright disc"
(half-maximum) as the noise level rises. As noise grows the disc expands,
which is reported as approaching or entering the light.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, rng, savefig, quick_flag  # noqa: E402

R0, RMAX = 1.0, 90.0   # degrees


def cortex_to_r(x):
    """Inverse of the cortical position x = ln(1 + r/R0) (normalised)."""
    return R0 * (np.exp(x * np.log(1 + RMAX / R0)) - 1)


def bright_radius(rate, gen, spots_per_unit=4000, saturation=1.0):
    n = gen.poisson(rate * spots_per_unit)
    x = gen.random(n)
    r = cortex_to_r(x)
    edges = np.linspace(0, RMAX, 91)
    counts, _ = np.histogram(r, bins=edges)
    area = np.pi * (edges[1:]**2 - edges[:-1]**2)
    dens = counts / area
    bright = 1 - np.exp(-dens / saturation)            # perceived brightness saturates
    centers = (edges[1:] + edges[:-1]) / 2
    half = centers[np.argmax(bright < 0.5 * bright[0])] if np.any(bright < 0.5 * bright[0]) else RMAX
    return centers, bright, half


def main(quick=False):
    gen = rng(104)
    rates = [0.5, 1, 2, 4, 8, 16]
    fig, ax = plt.subplots(figsize=(6.5, 4))
    for rate in rates:
        c, b, half = bright_radius(rate, gen, spots_per_unit=2000 if quick else 20000)
        print(f"noise level x{rate:4.1f}: bright disc reaches half brightness at {half:5.1f} deg")
        ax.plot(c, b, label=f"noise x{rate}")
    ax.set(xlabel="eccentricity (deg)", ylabel="perceived brightness", title="Noise + cortical magnification = bright centre")
    ax.legend(fontsize=8)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
```

Output of `python run_toys.py 14/04 -v`:

```text
noise level x 0.5: bright disc reaches half brightness at  23.5 deg
noise level x 1.0: bright disc reaches half brightness at  31.5 deg
noise level x 2.0: bright disc reaches half brightness at  45.5 deg
noise level x 4.0: bright disc reaches half brightness at  62.5 deg
noise level x 8.0: bright disc reaches half brightness at  90.0 deg
noise level x16.0: bright disc reaches half brightness at  90.0 deg
```

![Blackmore's noise account of the "light at the end of the tunnel"](../figures/14_nde_tunnel/04_noise_bright_centre.png)

*Limits:* Uniform noise under an assumed magnification law; not fitted to reports.

</details>

<details>
<summary><b>Level 5: <code>05_hypoxia_timeline.py</code></b> (code, output, figure)</summary>

```python
"""Level 5 - a timeline of tunnel vision, tunnel imagery and loss of consciousness after the heart stops (illustrative model).
Status: [Contested] (labels as in the README's label table).

After cardiac arrest, brain oxygen falls roughly exponentially (time constant
of several seconds). Three thresholds are modelled, each tied to an
observation:
  * the visual field narrows from the periphery first, as in pilots'
    G-induced grey-out (peripheral retina and cortex fail at a higher
    oxygen level);
  * inhibitory interneurons fail before excitatory cells, so cortical
    excitability r rises past 0 and patterned activity (tunnel imagery)
    becomes possible (see toy 3);
  * global loss of consciousness at a lower level still.
With CPR, oxygen partly recovers and the sequence can run backwards. The
toy prints when each threshold is crossed for three arrest scenarios. All
time constants and thresholds are placeholders to be fitted to data such
as AWARE II's EEG recordings (Parnia et al. 2023); the ordering, not the
seconds, is the prediction.

Measured times that sit nearby are printed beside them. When 104 healthy people
pressed on an eye until its blood stopped, side vision went after 5.0 s and all
sight after 8.7 s, and sight was whole again 2.7 s after the blood came back.
After high g in a centrifuge, awareness took 5.3 s to come back (Whinnery &
Forster 2015, abstract read). An eye without blood is not a stopped heart, so the
stand-ins are left as they are.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag  # noqa: E402

TH_PERIPH, TH_DISINHIB, TH_LOC = 0.75, 0.6, 0.4    # fractions of normal oxygen
EYE_SIDES, EYE_ALL, EYE_BACK = 5.04, 8.73, 2.74    # s, one eye with its blood stopped (Whinnery & Forster 2015)
AWARE_BACK = 5.29                                  # s, awareness after high g, from the same paper


def measured_beside(t):
    """The measured times, and what fade time would give them with this toy's own first threshold."""
    ours = crossing(t, oxygen(t), TH_PERIPH)
    print(f"measured, one eye with its blood stopped: side vision gone at {EYE_SIDES:.1f} s, all sight at {EYE_ALL:.1f} s, "
          f"sight whole again {EYE_BACK:.1f} s after the blood returns")
    print(f"    the stand-in has side vision going at {ours:.1f} s; to go at {EYE_SIDES:.1f} s its fade time would have to be "
          f"{-EYE_SIDES / np.log(TH_PERIPH):.0f} s and not 7")
    print(f"    after high g awareness came back at {AWARE_BACK:.1f} s, {AWARE_BACK - EYE_BACK:.1f} s later than an eye's sight does")


def oxygen(t, tau=7.0, cpr_at=None, cpr_level=0.55, tau_cpr=10.0):
    """Exponential fall; with CPR, relaxation toward a partial level cpr_level."""
    o = np.exp(-t / tau)
    if cpr_at is not None:
        oc = np.exp(-cpr_at / tau)
        o = np.where(t > cpr_at, cpr_level + (oc - cpr_level) * np.exp(-(t - cpr_at) / tau_cpr), o)
    return np.clip(o, 0, 1)


def field_radius(o, rmax=90.0):
    """Visual-field radius still working: the periphery drops out as oxygen falls."""
    return rmax * np.clip((o - TH_LOC) / (1 - TH_LOC), 0, 1)**1.5


def crossing(t, o, th):
    idx = np.argmax(o < th)
    return t[idx] if o[idx] < th else None


def recovery(t, o, th):
    below = o < th
    if not below.any():
        return None
    first = np.argmax(below)
    back = np.argmax(~below[first:])
    return t[first + back] if back > 0 else None


def main(quick=False):
    t = np.linspace(0, 60, 1201 if quick else 6001)
    scenarios = {"no CPR": None, "CPR at 5 s": 5.0, "CPR at 12 s": 12.0}
    fig, ax = plt.subplots(1, 2, figsize=(11, 4))
    for name, cpr in scenarios.items():
        o = oxygen(t, cpr_at=cpr)
        marks = {k: crossing(t, o, th) for k, th in
                 [("peripheral loss", TH_PERIPH), ("disinhibition (tunnel imagery possible)", TH_DISINHIB),
                  ("loss of consciousness", TH_LOC)]}
        print(f"{name}: " + "; ".join(f"{k} at {v:.1f} s" if v is not None else f"{k}: never" for k, v in marks.items()))
        back = recovery(t, o, TH_LOC)
        if back is not None:
            print(f"    oxygen climbs back above the consciousness threshold at {back:.1f} s (awareness during CPR possible)")
        ax[0].plot(t, o, label=name)
        ax[1].plot(t, field_radius(o), label=name)
    measured_beside(t)
    ax[1].plot([EYE_SIDES, EYE_ALL], [90, 0], "k^", ms=7, label="measured in one eye:\nsides go, all goes")
    ax[1].legend()
    for th in (TH_PERIPH, TH_DISINHIB, TH_LOC):
        ax[0].axhline(th, color="k", lw=0.5, ls=":")
    ax[0].set(xlabel="time after arrest (s)", ylabel="brain oxygen (fraction)", title="Oxygen and thresholds")
    ax[1].set(xlabel="time after arrest (s)", ylabel="working visual field radius (deg)", title="Tunnel vision")
    ax[0].legend()
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
```

Output of `python run_toys.py 14/05 -v`:

```text
no CPR: peripheral loss at 2.0 s; disinhibition (tunnel imagery possible) at 3.6 s; loss of consciousness at 6.4 s
CPR at 5 s: peripheral loss at 2.0 s; disinhibition (tunnel imagery possible) at 3.6 s; loss of consciousness: never
CPR at 12 s: peripheral loss at 2.0 s; disinhibition (tunnel imagery possible) at 3.6 s; loss of consciousness at 6.4 s
    oxygen climbs back above the consciousness threshold at 21.0 s (awareness during CPR possible)
measured, one eye with its blood stopped: side vision gone at 5.0 s, all sight at 8.7 s, sight whole again 2.7 s after the blood returns
    the stand-in has side vision going at 2.0 s; to go at 5.0 s its fade time would have to be 18 s and not 7
    after high g awareness came back at 5.3 s, 2.5 s later than an eye's sight does
```

![a timeline of tunnel vision, tunnel imagery and loss of consciousness after the heart stops (illustrative model)](../figures/14_nde_tunnel/05_hypoxia_timeline.png)

*Limits:* Placeholder parameters; illustrative oxygen curve and thresholds, not patient data. The measured times beside them are for one eye with its blood stopped, and for awareness after high g, not for a stopped heart.

</details>
