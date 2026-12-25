# Space Dealer Study AS-049

Zenodo version 1.1.0: [10.5281/zenodo.25618859](https://doi.org/10.5281/zenodo.25618859). Previous version 1.0.0: [10.5281/zenodo.25089233](https://doi.org/10.5281/zenodo.25089233). [All versions](https://doi.org/10.5281/zenodo.25089232).

**A Four-Year Grey Occultation of the Kepler-Field Giant KIC 8633785, a Two-Year Dimming of the Red Giant KIC 9962694, 105 Long-Period Eclipsing Binaries, New Magnetic Chemically Peculiar Stars, and a Prior-Art Audit of 3,013 Candidates from Combined Gaia DR4, ZTF and NEOWISE Light Curves**

- **Author:** Sean Russell (Space Dealer, Slop Dealer Research Institute, Perth, WA, Australia)
- **Date:** 11 December 2026
- **Citation:** see `CITATION.cff` and the GitHub commit for this version.
- **Verification:** `python verify_as049.py` (Python standard library only)

---

## Abstract

We combined three sky surveys that watched the same stars over different years: Gaia DR4 (2014 to 2020), the Zwicky Transient Facility (2018 to 2025) and NEOWISE in the mid-infrared (2014 to 2024). Joining them gives each star an eleven-year light curve. That baseline is long enough to catch slow events that a single survey sees only in part. The standout is KIC 8633785, a distant K giant. From late 2017 it faded by about 20 per cent and stayed faint for about four years before recovering in 2022. The dimming is almost the same at all wavelengths, from blue light to the infrared, which points to something large and opaque passing in front of the star, such as a dusty disk around an unseen companion. A second giant, KIC 9962694, dimmed by 7 to 10 per cent for two years (2019 to 2021). We also report 105 long-period eclipsing binaries in the Kepler field and corrected periods for 19 catalogued ones. We add new magnetic chemically peculiar stars found from their colour changes, two of them confirmed by TESS. Finally, we audited 3,013 stars for earlier reports and searched variable-star catalogues for a selected set of 2,275 targets.

**Key findings**

- **KIC 8633785 (Gaia DR4 2079858258356163200):** a single 0.22 mag occultation lasting about four years (late 2017 to 2022) of a K giant at about 5 kpc. The depth ratios are BP/RP 1.33 and ZTF g/r 1.22, and the NEOWISE W1 deficit is 0.10 mag at minimum, so A_W1/A_G is 0.45 to 0.50 against about 0.05 for interstellar dust. The occultation is nearly grey. The star has no entry in any variable-star catalogue we could reach, and no SIMBAD entry.
- **KIC 9962694 (Gaia DR4 2080526417828081792):** a single shallow dimming lasting about 700 days (2019 to 2021), seen in Gaia G, BP and RP and in ZTF g and r. The star is flat in 2014 to 2018 and 2021 to 2025. Kepler (2009 to 2013) shows no dips, and its oscillations are not detected.
- **105 long-period eclipsing binaries** with periods of 8 to 166 days. TESS confirms 41 of them at the predicted eclipse times and 14 more are probable (version 1.1.0; version 1.0.0 had 11 confirmed). The most striking is Gaia DR4 2126613100540607360: its two eclipses come only 5.4 days apart in a 60.26 day orbit, so the orbit is very elongated (eccentricity at least 0.71). They also include a detached K-dwarf pair with twin 0.85 mag eclipses at P = 165.85 d (Gaia DR4 1440742587555790976). Two entries are not new: KIC 9643043 is in VSX at the same period, and the eclipses at Gaia DR4 2129781927409995008 belong to its neighbour KIC 11298815 (corrected in version 1.1.0). Seven are on the unvetted machine-learning target list of the TESS eclipsing-binary catalogue, without an ephemeris.
- **19 corrected eclipsing-binary periods:** periods in Gaia DR4 and in a TESS catalogue that are wrong by factors of 2 to 70. The full Gaia DR4 plus ZTF fold recovers the true period. For one of them, KIC 9963461, the true period was already in the Kepler eclipsing-binary catalogue, so the error is in Gaia DR4 alone.
- **Magnetic chemically peculiar (alpha2 CVn) stars:** these show anti-phase g and r modulation. Two are new and confirmed by TESS (Gaia DR4 2238606640522778624 at P = 2.0305 d and 2194782958901129984 at P = 1.5936 d). We also give 16 further candidates and 4 known variables recovered blind. Ten candidates have no entry in any catalogue we checked. The other six are catalogued under other classes: three as RS CVn stars (one of them at 10,000 K, too hot for that class), one as a contact binary at twice our period, and two as Gaia DR3 pulsators. For one of the pulsators, a Gaia signal flagged as spurious proves to be real.
- **An aperiodic dust-like dipper** (Gaia DR4 2080279096432270976): 0.1 to 0.4 mag dips in 2016 to 2019, deeper in the blue and confirmed by a Gaia transit inside a ZTF dip. It has been quiet since 2020. It is a catalogued variable (Gaia DR3, VSX, ZTF periodic catalogue), but its catalogued periods are fits to the dips.
- **Prior-art audit:** we checked all 3,013 stars in our findings database against our own earlier releases, Gaia DR3 variability and orbit tables, the ZTF alert stream and Zenodo. The original TESS Objects of Interest check recorded outcomes for 3,011 stars. We checked a set of 2,275 targets (2,274 from the original audit plus one additional release target) against VSX, ASAS-SN, ZTF periodic variables, the Multiple Star Catalogue and the Kepler and TESS eclipsing-binary catalogues. Of these, 315 already have an entry in at least one of them (309 in VSX), and 35 more appear only on the unvetted TESS machine-learning target list. Of the 179 stars in this release, 24 have a catalogue entry and 7 are only on the unvetted list; each table flags them and gives their catalogued periods. The Zenodo identifier search returned zero matches. We excluded 23 stars found in our earlier releases. SIMBAD identified 1,231 of the 3,013 stars. In this release it identified one star we had misread: an object we took for a reddened hot star is a spectroscopically confirmed quasar. It also showed that a white dwarf on which we found a 14.78 h period is already well studied for its gas disc. Table 8 gives each service's target count. The 3,013-star SIMBAD and ZTF totals exclude the additional release target. The original TESS search recorded 3,011 empty cones and two stars with no recorded outcome. On 11 December 2026 we repeated the five-arcsecond search for all 3,013 stars against 8,175 entries in the NASA Exoplanet Archive TOI table. All 3,013 cones were empty.

---

## 1. Key Discoveries and Results

### 1.1 A four-year grey occultation of the K giant KIC 8633785

| Property | Value |
|---|---|
| Gaia DR4 source_id | 2079858258356163200 |
| Other names | KIC 8633785, 2MASS J19403378+4443214 |
| Position (ICRS) | RA 295.140724, Dec +44.722616 |
| G, BP-RP | 14.74, 1.39 |
| Parallax | 0.187 +- 0.011 mas (about 5 kpc) |
| Star | K giant: KIC Teff 4751 K, log g 3.32; Gaia GSP-Spec log g 2.84 |
| Gaia DR4 yearly G offsets | 2014 to 2017: -0.03 to -0.01; 2018: +0.14; 2019: +0.18; 2020: +0.13 mag |
| Depth at minimum | G about 0.22 mag (2019); BP/RP depth ratio 1.33 |
| ZTF g/r depth ratio (2019 against 2025) | 1.22 |
| NEOWISE W1 minus 23 comparison stars | +0.04 (2018.3), +0.10 (2018.8), +0.07 to +0.09 (2019 to 2021), back to baseline by 2022.8 |
| A_W1 / A_G | 0.45 to 0.50 (interstellar dust: about 0.05) |
| Duration | fade from late 2017, minimum 2019, baseline again in 2022 |

![KIC 8633785: Gaia DR4, ZTF and NEOWISE](figures/fig1_kic8633785_decade.png)

*Figure 1. KIC 8633785. Top: Gaia DR4 G, BP and RP epochs and ZTF g and r (10-day medians, ZTF tied to Gaia G over 2018 to 2020; the g zero point is tied to r after the event). Bottom: NEOWISE W1 and W2 per-visit offsets relative to 23 comparison stars within 6 arcmin. All are magnitude offsets from the 2014 to 2017 baseline; fainter is down.*

The Gaia light curve is flat to about 0.02 mag for three years, then falls through 2018 and bottoms out in 2019. ZTF, which began in 2018, follows the same fall and shows the recovery from 2020 to 2022. The fade is slightly deeper in blue light (BP/RP 1.33, g/r 1.22), but the mid-infrared deficit is half as deep as the optical one. Interstellar-type dust would dim W1 by only about one twentieth of G. Something that dims the infrared nearly as much as the optical must be made of grains much larger than a micron or must be an optically thick screen covering part of the star.

A K giant of this gravity has a radius of a few to about ten solar radii. To cover a fifth of its disk for four years, the occulting structure must be tens of AU long at orbital speeds. That size and the grey colour match the known class of disk eclipses of giants. In those systems, an extended opaque disk around an unseen companion crosses the giant once per long orbit, as in epsilon Aurigae, TYC 2505-672-1 and Gaia17bpp. We found no prior report of variability for this star in VSX, ASAS-SN, the ZTF periodic catalogue, Gaia DR3, TESS Objects of Interest or Zenodo. Gaia DR3 gives it no variability classification (phot_variable_flag NOT_AVAILABLE). ZTF's alert stream holds it as ZTF18aapzcqx with 630 alert detections and an automated "periodic" label, which reflects the slow fade rather than a period. SIMBAD has no object within 5 arcsec and none under its KIC or Gaia identifiers.

### 1.2 A two-year dimming of the red giant KIC 9962694

KIC 9962694 (Gaia DR4 2080526417828081792, G 13.72) is a red giant. Gaia FLAME gives R = 9.7 R_sun, M = 2.5 M_sun and L = 56 L_sun. Its Kepler long-cadence light curve (quarters 1, 2, 3, 6, 10 and 14) shows strong granulation but no oscillation mode comb. A validation giant of similar brightness shows its modes at 10 and 24 sigma in split halves. The missing modes are therefore suggestive of suppression but do not prove it, because the expected amplitude for 2.5 M_sun is about a third of the validation star's. In 2019 the star began a single dimming of about 0.07 mag in ZTF and 0.10 mag at Gaia peak. The dimming is seen in all three Gaia photometers and in both ZTF bands, slightly deeper in the blue, and ends in 2021. Before and after, the star is flat to about 0.02 mag. Gaia epoch radial velocities scatter at the level of their errors (33 epochs), and the star has no Gaia non-single-star solution. Earlier catalogues list it only as an activity or flare variable (Debosscher et al. 2011; Gavras et al. 2023) or a LAMOST/ZTF variable candidate (Xu et al. 2022). None of them reports a dimming event, and SIMBAD has no entry for the star.

![KIC 9962694: Gaia DR4 and ZTF](figures/fig2_kic9962694_decade.png)

*Figure 2. KIC 9962694, as Figure 1 without the infrared panel.*

### 1.3 Long-period eclipsing binaries in the Kepler field

We searched the ZTF light curves of field 766 (the Kepler field) for sparse, deep eclipses. A finder folds each light curve over a grid of long periods and scores the fold against the out-of-eclipse scatter. A period arbiter then resolves factor-of-two ambiguities. Of 2,661 folded stars, 219 are significant. Among these, 29 are Kepler eclipsing binaries whose ZTF periods all agree with Kepler's (the arbiter corrected 7 that the finder had at twice the period), 56 are Gaia DR4 ECL stars, and 119 had no variable-catalogue entry when swept on 10 December. Table 2 lists them with Gaia identifications. The audit of 11 December (Section 3) found one of them in VSX at the same period: KIC 9643043, 5.0 arcsec away, so it is the same system or a blend and is not new. Seven more are on the list of about 900,000 unvetted machine-learning targets published with the TESS eclipsing-binary catalogue (Kostov et al. 2025, table 2), which gives no period or ephemeris. The rest have no entry in the catalogues we audited. In version 1.0.0 we predicted eclipse times for 39 and tested them in TESS one eclipse at a time. Eleven systems were listed as confirmed. A 93.16 d system (Gaia DR4 2079678316407046528, G 14.4) shows 6 of 7 predicted eclipses at 7 to 22 sigma, against 6 of 180 random windows.

**Stacked TESS test (version 1.1.0).** We then tested all 88 systems still listed as not confirmed by averaging every predicted eclipse of a star and comparing that average with the same average at all other orbital phases. The results are in Table 9: 30 are confirmed, 14 are probable, 42 are undecided and one has no predicted eclipse inside its TESS data. Undecided does not mean refuted, because TESS is usually too noisy for these faint stars. The remaining one, Gaia DR4 2129781927409995008, is a correction. The light drops 14 arcsec from that star, beside KIC 11298815, a catalogued eclipsing binary 10.7 arcsec away with the same 5.7386 d period. It was wrongly listed without a prior entry in version 1.0.0.

For the 44 confirmed and probable systems, the position of the fading light in the TESS pixels agrees with our star, and no resolved Gaia neighbour that is bright enough fits as well, apart from close companions within 2 arcsec of three of them. A period can still be wrong by a factor of two. It is secure for 15 of the 44, which show two distinguishable eclipses. Twelve have two similar eclipses half a cycle apart, so the true period could be half the listed one. Seventeen show one eclipse per cycle, so it could be twice the listed one.

![Stacked TESS confirmations](figures/fig9_tess_stacked_confirmations.png)

*Figure 9. Six systems confirmed in version 1.1.0. Left: ZTF g (green) and r (red). Right: TESS, averaged in 0.15 d bins with neighbouring light allowed for. In the top row the two eclipses are 5.4 days apart in a 60.26 day orbit.*

![TESS-confirmed long-period eclipsing binaries](figures/fig3_long_period_ebs_tess_confirmed.png)

*Figure 3. Five TESS-confirmed systems: ZTF r (red), ZTF g (green) and Gaia DR4 G (black rings) folded on the finder's period, with a zoom on the primary eclipse. Titles give G, period, eclipses seen, detection significance and secondary phase.*

Outside the Kepler field, a Gaia DR4 visit-level dip search found Gaia DR4 1440742587555790976 (G 17.85, BP-RP 1.49, parallax 0.655 +- 0.052 mas, M_G about 6.9). It has a 0.8 mag drop at its last Gaia epoch (MJD 58850.7), which ZTF recorded on the same night. Folding the ZTF light curve shows twin 0.85 mag eclipses half a cycle apart at P = 165.85 d, so the system is a detached pair of K dwarfs. The half period, 82.92 d, cannot be excluded. Eclipse times scatter by up to a day about a linear ephemeris, which suggests a slightly eccentric orbit or a small period error.

![K-dwarf eclipsing binary](figures/fig7_k_dwarf_eb_165d.png)

*Figure 7. Gaia DR4 1440742587555790976 folded at 165.85 d (top) and at the half period (bottom).*

### 1.4 Corrected eclipsing-binary periods

For 37 Gaia DR4 eclipsing binaries with long periods in the field, our period differs from the Gaia DR4 value in 26 cases. A fold of the full Gaia plus ZTF light curve favours our period in 24 of them. The phase dispersion statistic theta is 0.05 to 0.5 at our periods and 0.7 to 0.93 at the Gaia ones. Table 3 lists 18 of these, checked by eye, plus TIC 351189536 from the TESS ten-thousand-EB catalogue (Kostov et al. 2025). Its 5.3355 d period is half the true 10.6726 d, because ZTF sees unequal eclipses (g depths 0.15 and 0.35, p = 1.7e-4). Most Gaia errors are short-period aliases of systems whose true periods are 10 to 50 days. The audit shows that one of the 19, KIC 9963461, already has the correct period (10.58157 d) in the Kepler eclipsing-binary catalogue (Kirk et al. 2016), so only the Gaia DR4 value is new as an error. For three others, VSX carries Gaia DR3 periods (4.012, 5.984 and 65.72 d) that disagree with both Gaia DR4 and our value. Table 3 gives every catalogued period next to ours.

![Period corrections](figures/fig8_period_corrections.png)

*Figure 8. Corrected period against catalogue period. Lines mark ratios of 0.5, 1, 2, 3 and 10.*

### 1.5 Magnetic chemically peculiar stars from anti-phase colour modulation

Magnetic chemically peculiar (Ap, alpha2 CVn or ACV) stars rotate with surface abundance spots, so their brightness changes in opposite directions in different filters. We searched for this anti-phase g and r modulation in ZTF fields 766 and 828. The search first masked systematic colour periods that are common to many stars: the lunar 29.5 d period, a 46 d period and their daily aliases. It recovers, blind, two spectroscopically confirmed ACV stars (Faltova et al. 2021), which shows the method works.

| Gaia DR4 source_id | G | Period (d) | Teff (K) | Status |
|---|---|---|---|---|
| 2238606640522778624 | 14.06 | 2.0305 | 8540 | new; TESS sectors 16, 17, 40, 41, 55 and 56 show the 2.0305 d double wave at 13.7 to 17.6 sigma |
| 2194782958901129984 | 12.45 | 1.5936 | 8010 | new; TESS (7 sectors) at 141 sigma |
| 2248564127062135168 | 14.65 | 1.9815 | 7990 | candidate; textbook anti-phase, r double-humped, colour amplitude 0.062 mag. Catalogued as a ZTF contact binary at 3.9635 d, twice our period (Chen et al. 2020); a contact binary does not change colour in anti-phase, so we propose reclassification |
| 2247697849338525184 | 14.14 | 8.8783 | 6650 | candidate; cool for an Ap star. Catalogued as an RS CVn star at the same period (VSX; Chen et al. 2020) |
| 2243957035903446528 | 13.56 | 4.0378 | 8410 | Gaia DR3 period flagged as spurious (Holl et al. 2023) is real: ZTF finds the same 4.0378 d independently, with an ACV-like anti-phase colour wave. Gaia DR3 classifies it as DSCT/GDOR |
| 2236823507541721216 | 15.71 | 0.8129 | 10000 | listed as an RS CVn star (VSX, ZTF); at 10,000 K it is an ACV or rotating Ap star |

![ACV stars](figures/fig4_acv_antiphase.png)

*Figure 4. Four magnetic chemically peculiar stars and candidates: the two TESS-confirmed stars, then 2248564127062135168 and 2247697849338525184, which are catalogued as a contact binary and an RS CVn star. Left: ZTF g (green) and r (red) folded on the rotation period, with binned medians. Middle: binned g - r colour. Right: r fold split into the first and second halves of the data, showing that the signal is stable.*

Table 4 has all 22 stars. Four faint, distant, colour-dominated stars lie 1 to 2 kpc from the Galactic plane. They would be new members of the known group of chemically peculiar stars far from the plane (Faltova et al. 2023), not a new class.

### 1.6 Dimming and dipping events

Table 6 lists nine one-off events. One of them we first read as a reddened hot star with irregular variability. SIMBAD identifies it as PSO J293.6936+37.7769, a quasar behind the Galactic plane confirmed by spectroscopy (Fu et al. 2022). Its Gaia DR4 parallax (-0.08 +- 0.04 mas) and near-zero proper motion agree, so its variability is that of a quasar, and the table keeps it with that label. The strongest event is Gaia DR4 2080279096432270976 (G 17.29), an A/F star (Teff 8,400 K) at about 4.6 kpc. Between 2016 and 2019 it went through aperiodic, blue-deeper dimming of 0.1 to 0.4 mag. One Gaia DR4 transit falls inside the 2018 ZTF dip and is 0.22 mag faint, which confirms that dip independently. The star has been quiet since 2020. Its catalogued Gaia DR3 eclipsing period of 2.638 d and its 0.1099 d period in VSX and the ZTF periodic catalogue (where it is labelled RS CVn) are both fits to these dips, because ZTF shows no eclipses at either period. In the LMC, Gaia DR4 4651668491786276736, an early-B star at 22,450 K, dropped sharply and greyly by 0.25 to 0.33 mag between MJD 58480 and 58540 and stayed faint to the end of DR4. That could be the onset of a long eclipse or an unusual fade. Gaia DR3 classifies the star as a variable of the Be, gamma Cas, S Dor or Wolf-Rayet group (probability 0.14), but no catalogue describes the step.

![Dipper and recovery dip](figures/fig5_dipper_and_recovery_dip.png)

*Figure 5. ZTF g and r light curves of the dust-like dipper (two dips) and of a 10 per cent dip with a 25-day linear recovery on the G dwarf Gaia DR4 2129778555857603200.*

![LMC B star](figures/fig6_lmc_b_star_step.png)

*Figure 6. Gaia DR4 G, BP and RP of the LMC B star 4651668491786276736; the grey band marks the step.*

### 1.7 Periodic objects below the main sequence

Table 5 lists 22 periodic objects below the main sequence: 12 candidates, 8 known objects recovered blind and 2 rejected. The candidates include:

- a 14.78 h period on Gaia DR4 2127665711125011456 (BP-RP -0.18, M_G 11.1). We first read it as a binary. SIMBAD shows the star is a well-studied metal-polluted white dwarf with a circumstellar gas disc (Doyle et al. 2023; Rogers et al. 2024), so we withdraw the binary reading. We have not checked whether the period is already reported;
- an 83-minute variable (KIC 11704225, G 19.85) whose XP spectrum shows a cool white dwarf with a late-M companion;
- a 2.58 h system (KIC 9842786, G 19.35).

The known objects recovered blind include the first pulsating extremely low-mass white dwarf, SDSS J184037.78+642312.3, and the post-common-envelope binary GD 543.

---

## 2. Observations, Data and Sample Selection

- **Gaia DR4** (ESA): epoch photometry in G, BP and RP over 66 months (July 2014 to January 2020) for 29.0 million stars in 18 sky regions, including the Kepler field, the north ecliptic pole and the LMC, plus gaia_source, the variability classifier and eclipsing-binary tables.
- **ZTF** (IRSA): public g and r light curves from March 2018 to late 2025 for all stars in ZTF fields 766 (the Kepler field) and 828 (Cepheus and Draco), plus the IRSA light-curve service for single targets elsewhere.
- **NEOWISE-R** (IRSA): single-exposure W1 and W2 photometry (2014 to 2024), with per-visit medians differenced against comparison stars within 6 arcmin.
- **Kepler** long-cadence light curves (MAST) and **TESS** full-frame-image cutouts (TESScut) for back-prediction tests.
- **Prior-art catalogues:**
  - AAVSO VSX, ASAS-SN variables (II/366), ZTF periodic variables (Chen et al. 2020), the Multiple Star Catalogue (Tokovinin 2018), Kepler eclipsing binaries (Kirk et al. 2016) and TESS eclipsing binaries (Kostov et al. 2025), all through VizieR;
  - Gaia DR3 vari_summary, vari_classifier_result and nss_two_body_orbit;
  - SIMBAD, through its mirror at the Center for Astrophysics, by position and by Gaia DR3 identifier;
  - the NASA Exoplanet Archive TOI table;
  - the ALeRCE ZTF alert broker;
  - Zenodo.

Sample cuts differ by search and are given in the table headers and Section 3. All Gaia identifiers are DR4 source_ids, which match DR3 for all but 57 of the 3,013 audited stars.

## 3. Methodology and Validation

- **Visit-level Gaia dips:** we grouped transits into visits (gaps under 0.5 d) and kept visits where at least two thirds of the G transits were 4 sigma low and BP and RP agreed (median z of 2.5 or more in each). We removed artefacts using three tests: scan coherence (many stars dipping in the same 0.05-day bin across adjacent regions), bright neighbours within 4 arcsec, and astrometric quality (RUWE under 1.4, few multi-peak windows). An eclipse-model test removed dips explained by the Gaia DR4 eclipsing-binary solution.
- **Multi-year steps and episodes:** we used 200-day Gaia bins with runs of 1 to 7 bins that are offset from flat surroundings, with matching signs in BP and RP. We required at least 6 sigma in G and at least 3 sigma in each of BP and RP.
- **Decade panels:** we tied ZTF to Gaia G over the 2018 to 2020 overlap and corrected for slow drifts against stars of similar brightness on the same CCD quadrant. NEOWISE is differenced against an ensemble of comparison stars.
- **Sparse-eclipse finder and period arbiter:** these recover all 29 Kepler eclipsing-binary periods in the field. They detect eclipses deeper than about 0.12 mag, so recall for P > 10 d Kepler EBs is 24 of 190.
- **Colour periodograms:** we searched g - r colour for periodic signals, masked systematic periods shared by many stars, measured the colour phase against brightness, and checked stability with split halves.
- **Back-prediction:** we predicted eclipse and rotation signals from ZTF and Gaia and tested them in TESS (eclipse windows against random windows) and in Kepler.
- **Stacked TESS test (version 1.1.0):** we summed 3 by 3 pixels, removed slow trends with a 2 day running median, binned to 30 minutes and averaged all predicted eclipses with weights from each sector's scatter. "Probable" means above 5 sigma with at most 1% of other phases as deep, thresholds fixed beforehand. "Confirmed" also needs more than 7.6 sigma, timing within 0.1 d, over a quarter of the ZTF depth and at least two eclipses. That stricter rule was set after scoring 61 of the 88 systems, because 4 of 517 trials with another star's orbit passed the first rule. None of 732 such trials passes the stricter rule, and five systems already confirmed all pass the first. We located the fading light by fitting a star image to the in-eclipse pixels, and rechecked all 105 systems against ten variable-star tables on VizieR within 25 arcsec on 25 December 2026. SIMBAD was unavailable that day, so its result is from 11 December.
- **Catalogue audit:** for each star and each catalogue we recorded hit, near, miss or failed, so that a lookup that did not answer is never read as "no match". AAVSO's direct interface began refusing automated requests during the run. VSX was then queried through a VizieR mirror, as were the other VizieR catalogues, because the Strasbourg and CfA VizieR services were unavailable on 11 December 2026. A match only in table 2 of the TESS eclipsing-binary catalogue (about 900,000 unvetted machine-learning targets with no ephemeris) is recorded as a separate status, not as a known eclipsing binary. Every table lists the periods that other catalogues give for each star. SIMBAD was matched by position within 5 arcsec and then, for stars not found that way, by Gaia DR3 identifier. The second pass finds high-proper-motion stars whose J2000 SIMBAD position lies more than 5 arcsec from the Gaia epoch position; it added 10 stars, among them the white dwarf L 50-73.

**Null results and systematics found on the way:**

- Colour-only Gaia DR4 epoch signals are instrumental: colour varies by 0.03 to 0.4 mag while G stays flat to 1 to 2 mmag, at scanning-law periods of 21 to 29, 41, 63 and 76 d.
- Colour phase is bimodal (in phase or anti-phase) in 285 clean colour-periodic stars; no star varies in quadrature.
- Gaia stars that redden as they brighten are LMC Be stars, bulge long-period variables and a few eclipsing binaries.
- There are no dark companions with m2_min > m1 among 360,000 radial-velocity-variable stars after S/N and neighbour cuts.
- All brightenings caught by two telescopes fail the Gaia G/BP/RP consistency test.
- ZTF shows two field-wide artefacts: deep scattered epochs in the 2018 high-cadence season and a detector patch near (294.38, +48.50) in early 2025.

## 4. Discussion and Observational Follow-Up

KIC 8633785 is the most interesting object here. A grey, four-year, 20 per cent occultation of a giant is what a disk around an unseen companion produces when it passes in front of the star. Few such systems are known, and each has taught a lot about disks in binaries.

**Tests for KIC 8633785:**

1. Spectroscopy now (V about 15.3, a 2 to 4 m telescope) to look for a companion's lines and for shell absorption from residual disk material.
2. Archival photographic plates (DASCH, 1890 to 1990), which may show earlier eclipses and so give the orbital period.
3. Infrared photometry for excess emission from a warm disk.
4. Continued monitoring, because a secondary eclipse or a dust tail could follow.

**Caveats for KIC 8633785:**

- The infrared recovery in W2 is noisier than in W1.
- ZTF's zero point relative to Gaia is uncertain at about 0.03 mag after 2022.

KIC 9962694 is a weaker case: a shallow, slightly blue-deeper dimming of a 2.5 M_sun giant. Spectra and DASCH plates would tell whether it recurs.

For the eclipsing binaries, the TESS-confirmed long-period systems and the K-dwarf pair are well suited to radial-velocity follow-up. The pair is at G 17.85, so it needs an 8 m class telescope for velocities; its eclipses can be timed from 1 m class telescopes. The magnetic chemically peculiar candidates need one classification spectrum each, at G 12.5 to 14.7 with a 1 to 2 m telescope, to look for Si, Cr, Eu and Sr peculiarities. Gaia DR4 2080279096432270976 should be watched for new dips, since its activity stopped in 2020.

The first target is Gaia DR4 2126613100540607360 (G 15.74). Radial velocities over one 60.26 day orbit would measure its eccentricity and masses.

## 5. Data Availability and Reproducibility

| File | Content |
|---|---|
| `tables/table1_multiyear_dimming_giants.csv` | KIC 8633785 and KIC 9962694 |
| `tables/table2_long_period_eclipsing_binaries.csv` | 105 long-period eclipsing binaries |
| `tables/table3_corrected_eclipsing_binary_periods.csv` | 19 corrected periods |
| `tables/table4_chemically_peculiar_and_colour_variables.csv` | 22 magnetic chemically peculiar stars, candidates and colour variables |
| `tables/table5_periodic_below_main_sequence.csv` | 22 periodic objects below the main sequence |
| `tables/table6_dimming_and_dipping_events.csv` | 9 dimming and dipping events |
| `tables/table9_tess_stacked_eclipse_test.csv` | stacked TESS test of 88 systems, with eclipse epochs and period status |
| `tables/table7_prior_art_per_star.csv` | per-star result for every catalogue checked |
| `tables/table8_catalogue_audit_summary.csv` | counts of distinct Gaia IDs by catalogue, target set and outcome |
| `figures/` | Figures 1 to 9 (300 DPI) |
| `verify_as049.py` | standard-library verification against the live Gaia archive and VizieR |

Run `python verify_as049.py`. It checks the file checksums, every star's Gaia DR4 position and G magnitude, the flagship star's parallax and colour, the absence from Gaia DR3 variability tables of every star listed without one, the outcome totals for each audit target set, the internal consistency of the tables, the VSX status of KIC 8633785, the SIMBAD status of both dimming giants, and the SIMBAD quasar type of the corrected Table 6 object.

## 6. Acknowledgments and References

This work uses data from the European Space Agency mission Gaia, processed by the Gaia Data Processing and Analysis Consortium. It also uses:

- the Zwicky Transient Facility, at the Samuel Oschin Telescope, Palomar Observatory;
- NEOWISE, a project of the Jet Propulsion Laboratory and Caltech funded by NASA;
- the Kepler and TESS missions, with data from MAST;
- the NASA/IPAC Infrared Science Archive;
- the ALeRCE broker;
- the AAVSO International Variable Star Index;
- VizieR (CDS, Strasbourg), through its mirror at IDIA, South Africa;
- the SIMBAD database (CDS, Strasbourg), through its mirror at the Center for Astrophysics.

Prior designations and papers credited: KIC (Brown et al. 2011); SIMBAD (Wenger et al. 2000); Fu et al. 2022 (PSO J293.6936+37.7769); Doyle et al. 2023; Rogers et al. 2024; Debosscher et al. 2011; Gavras et al. 2023; Xu et al. 2022; Faltova et al. 2021 and 2023; Holl et al. 2023; Chen et al. 2020; Kirk et al. 2016; Kostov et al. 2025; IJspeert et al. 2024; Tokovinin 2018; Hermes et al. 2012; Morales-Rueda et al. 2005; Inight et al. 2021; Nebot Gomez-Moran et al. 2011; Oliveira da Rosa et al. 2024; Hernandez et al. 2024; Gentile Fusillo et al. 2021; Rodriguez et al. 2016 (TYC 2505-672-1); Tzanidakis et al. 2023 (Gaia17bpp).
