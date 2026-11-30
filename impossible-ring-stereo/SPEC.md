# Spec 5 — Physically impossible ring stereo (in/out bridgeheads, trans fusion)

| | |
|---|---|
| **Doc version** | 0.3 |
| **Date** | 2026-11-30 |
| **Status** | implemented on branch `feature/287-impossible-ring-stereo`, [PR #341](https://github.com/IUPAC-InChI/InChI/pull/341) (not merged) |
| **Author** | C. Müller |
| **Reviewers** | TBD |
| **Requirement prefix** | `RS-` |
| **Readiness** | ready — limits checked against the literature, warning text and scope (isolated bicycles) agreed, confirmed 2026-11-30 |
| **Kick-off documents** | [`docs/impossible-ring-stereo/`](../docs/impossible-ring-stereo/) |
| **Change history** | 0.1 (2026-10-23) — initial spec from [IUPAC-InChI/InChI#287]; strings measured with `atropisomers` 09043c1, standard options. 0.2 (2026-11-30) — implemented on `feature/287-impossible-ring-stereo` (`076cb68` tests, `6cac4d9` code, base `dev` `2e23453`). Literature check (§5.A): in,out-bicyclo[4.3.1]decan-10-one (bridge sum 8) and trans-bicyclo[4.1.0]heptanes are known, so in/out is flagged up to bridge sum 7 (was 8) and a 3-ring needs a trans partner of at least 6 (was 7). Warning text decided (§5.B). Only isolated bicycles are checked (§5.D), scope accepted by C. Müller. PR #341; site: examples page (molecules 141–156) and workflow diagram. Strings measured with `6cac4d9` and `dev` `2e23453`. 0.3 (2026-11-30) — review of PR #341 (F. Bänsch): label and atoms written as one string per component (an intervening warning could detach the atom list); cut lists end in `...`; the red `!` of the display structure is kept for ambiguous stereo only; DOIs for all limits, [MANN] for trans-[3.2.0] (humilisin E dropped: there the cyclononene is trans-fused to the bicycle); CI regression reference updated for two true positives; scope (§5.F, §5.G). Commits `f1a490b` tests, `66b7400` code. |

> Normative keywords (MUST/SHOULD/MAY) per [RFC 2119](../README.md#requirement-conventions-normative);
> shared glossary and conventions in the [README](../README.md).

## At a glance

- ✅ **Works (on the branch):** in isolated bicycles, in/out bridgeheads and too-small
  trans fusions warn "Impossible ring stereo: atoms a,b"; InChI, InChIKey and AuxInfo
  unchanged (RS-R1–RS-R3).
- ❌ **Missing:** cages and polycycles whose bridges branch (RS-R4), allenes in small rings
  (RS-R5), triple/Bredt bonds (RS-R6), tethered atropisomer axes (RS-R7).
- ▶ **Next:** review and merge [PR #341](https://github.com/IUPAC-InChI/InChI/pull/341); then RS-R4.

**Feature:** warn when a drawing shows ring stereo that cannot exist: a bridgehead
substituent pointing into a small cage, or a small ring fused trans. · **Branch:**
`feature/287-impossible-ring-stereo`, [PR #341](https://github.com/IUPAC-InChI/InChI/pull/341) · **Sources:** [IUPAC-InChI/InChI#287]
([snapshot](../docs/impossible-ring-stereo/issue-287.md)).

---

## 1. Problem

InChI encodes physically impossible ring stereo without a specific warning, so two drawings
of one compound get two InChIs. From #287, bridged-ring example 8 (`datasets/bicyclononane_in_out.mol`),
standard options, `dev` `2e23453`:

| Drawing | InChI stereo layers | Warning |
|---|---|---|
| as drawn: both bridgehead wedges the same way, one H inside the cage | `/t7-,8-/m0/s1` | "Ambiguous stereo: center(s)" |
| H on atom 8 flipped: both H outside (the real compound) | `/t6-,7+,8-` | "Ambiguous stereo: center(s); Not chiral" |

trans-Bicyclo[3.1.0]hexane, which cannot exist, gets `/t5-,6-/m0/s1` with no warning at all;
the real cis form gives `/t5-,6+`.

## 2. Target behaviour

Agreed in #287 (proposal by cm-beilstein; gblanke02 agreed to the warn-only behaviour,
2026-10-20, "under the assumption that the programming efforts are overseeable"); limits
and wording settled by C. Müller, 2026-11-30:

1. **Warn, do not change the InChI.** InChI identifies what was drawn, not what was meant.
   The warning is `Impossible ring stereo: atoms a,b` (input atom numbers of the two
   bridgeheads), added to any "Ambiguous stereo" warning, not replacing it. Each component
   writes the full string, e.g. `Impossible ring stereo: atoms 9,12; Impossible ring stereo:
   atoms 3,5`. libinchi returns `inchi_Ret_WARNING` instead of `inchi_Ret_OKAY`.
2. **The test.** Two bridgeheads A and B are joined by three bridges (atom chains, length
   ≥ 0; length 0 is the fusion bond). Order each bridgehead's neighbours (bridge 1,
   bridge 2, bridge 3, exo substituent), bridges matched end to end, and compare the two
   local parities. Out/out (cis for a fusion) always gives opposite parities; equal
   parities mean in/out (trans). The comparison does not depend on how the bridges are
   numbered or on mirroring, so no canonical numbering is needed.
3. **In/out bridgeheads (bridge length ≥ 1 for all three bridges):** impossible at bridge
   sum ≤ 7 ([2.2.1], [2.2.2], [3.2.1], [3.3.1], [4.2.1], …). in,out-Bicyclo[4.3.1]decan-10-one,
   sum 8, is known [WINKLER]; its in/out form is 42 kcal/mol above out/out (MMFF), while
   every sum-7 in/out form is ≥ 49 kcal/mol above or was not embedded at all. Sum 8 is
   not flagged, although our embedding found no in/out [4.2.2] or [3.3.2] (conservative).
   Embedding does not separate the cases (the PR #341 review embedded some warned ones);
   the limits rest on the literature.
4. **Trans ring fusion (one zero-length bridge):**

   | Smaller ring | Impossible when the partner ring is | Known boundary case |
   |---|---|---|
   | 3 | below 6 | trans-bicyclo[4.1.0]heptanes [PAUKSTELIS-KAO], trans-bicyclo[4.1.0]hept-3-ene [GASSMAN] |
   | 4 | below 5 | trans-bicyclo[3.2.0]heptane [MANN] |
   | ≥ 5 | — (allowed) | trans-hydrindane, trans-decalin |

5. **Small rings with multiple bonds** (warnings, not stereo; not implemented): E double
   bond below 8 (ring E/Z already ignored below 8), allene below 9, triple bond below 8,
   bridgehead double bond (Bredt) below bridge sum 7.
6. **Cages:** rule 2 for every bridgehead pair whose rings share ≥ 2 atoms; anything beyond
   that is left to 3D validators (not implemented).

## 3. Current implementation

All on `feature/287-impossible-ring-stereo` (`66b7400`).

| Stage | Location (function) | State |
|-------|---------------------|-------|
| Ring systems | `ichinorm.c` `MarkRingSystemsInp` | ✅ reused |
| Stereo parities, stored for the order (H, `neighbor[0..]`) | `ichister.c` `set_stereo_atom_parity` | ✅ reused |
| Hook after all parities are set (both pipelines: `ichimake.c`, `inchi_dll_a2.c`) | `ichister.c` `set_stereo_parity` → `MarkImpossibleRingStereo` | ✅ |
| Bridge search: walk 2-connected ring atoms from A until a 3-connected atom; all three walks must end at the same B, so only ring systems with exactly two branch atoms (isolated bicycles) are compared | `ichister.c` `FindBridgePartner`, `WalkRingBridge`, `RingNeighCount` | ✅ |
| Parity for the bridge order (count transpositions from the stored order) | `ichister.c` `ParityForOrder`, `ParityOrderPos`, `ExoNeighbor` | ✅ |
| Size limits (named constants `RS_MAX_IN_OUT_SUM`, `RS_MIN_TRANS_PARTNER_3/4`) | `ichister.c` `IsTooSmallForInOut` | ✅ |
| Flag on both bridgeheads | `extr_ct.h` `IMPOSSIBLE_RING_STEREO` (bit 64 of `bAmbiguousStereo`) | ✅ |
| Warning text with atom numbers | `runichi4.c` `GetProcessingWarningsOneInChI`, `ListImpossibleRingStereo` | ✅ |

The flag shares `bAmbiguousStereo` (visible to API callers as `NORM_ATOM.bAmbiguousStereo`);
`ichimake.c` masks it, so the display structure marks only ambiguous atoms red. InChI
strings never read the bit.

## 4. Requirements

| ID | Requirement | Priority | Status |
|----|-------------|----------|--------|
| RS-R1 | In/out bridgeheads with bridge sum ≤ 7 MUST raise a warning naming the bridgehead atoms. | Must | 🟡 implemented for isolated bicycles, not yet in the repo (branch `feature/287-impossible-ring-stereo`) |
| RS-R2 | Trans fusion of a 3-ring to a ring below 6, or of a 4-ring to a ring below 5, MUST raise the same kind of warning. | Must | 🟡 implemented for isolated bicycles, not yet in the repo (branch) |
| RS-R3 | The InChI and InChIKey MUST stay byte-identical with and without the check. | Must | 🟡 implemented, not yet in the repo (branch) |
| RS-R4 | Cages: the test SHOULD run for every bridgehead pair whose rings share ≥ 2 atoms. | Should | ❌ open — bridges that branch into further rings are skipped |
| RS-R5 | An allene in a ring below 9 SHOULD warn (with Spec 2, allenes). | Should | ❌ open |
| RS-R6 | A triple bond in a ring below 8 and a bridgehead double bond below bridge sum 7 COULD warn. | Could | ❌ open |
| RS-R7 | Tethered atropisomer axes too short for the drawn twist COULD warn (with Spec 4). | Could | ❌ open |

### Gates

Molecules and their sources: [datasets/DATASETS.md](datasets/DATASETS.md). Tests:
`INCHI-1-TEST/tests/test_executable/test_github_287.py`, 32 tests (31 molfiles: 28 cases
including one 3D pair with explicit H, G1, two components, an ambiguous centre in the second
component, one expected failure pinning the polycycle limitation), red on `dev` `2e23453`,
green on `66b7400`; `INCHI-1-TEST/tests/test_unit/test_github_287.cpp`, 2 tests (libinchi
return code).

- **G1** — the #287 molfile as drawn warns "Impossible ring stereo: atoms 2,8"; with the wedge on atom 8 flipped it does not. 🟡 passes, not yet in the repo (`test_warning_names_bridgeheads`).
- **G2** — trans-bicyclo[3.1.0]hexane and trans-bicyclo[2.2.0]hexane warn; their cis forms, trans-bicyclo[4.1.0], [5.1.0], [3.2.0] and trans-decalin do not; in/out [4.2.1] (sum 7) warns, in/out [4.3.1] (sum 8, known) does not. 🟡 passes, not yet in the repo (`test_impossible_ring_stereo`).
- **G3** — for every molfile the InChI equals the `dev` output (RS-R3). 🟡 passes, not yet in the repo (same test).

Further measurements (`6cac4d9` against `dev` `2e23453`; not repeated for `66b7400`, which
changes only the warning text and the display mask):

- InChI and AuxInfo identical for 5,612 InChIs: the bundled test SDFs, the dataset and
  example files of all specs and 22 natural products, standard and `-FixedH -RecMet`.
- The warning fires only on the molfiles meant to warn. Of the natural products only the
  isolated bicycles are actually checked (camphor, pinene, cineole, carane, thujone,
  tropinone, cocaine, epibatidine, hydrindanes); morphine, strychnine, paclitaxel, the
  steroids and other polycycles are skipped (§5.D).
- Inverting one bridgehead of camphor, cocaine or epibatidine (none embedded by us)
  warns each time: heteroatom bridges and substituted polycycles are covered.
- Library: `MakeINCHIFromMolfileText` returns the same message.

## 5. Open issues / risks

- ~~**A. Ring-size limits unverified.**~~ Resolved in 0.2: trans-bicyclo[4.1.0]heptanes are
  known [PAUKSTELIS-KAO], so the 3-ring limit moved from partner < 7 to partner < 6;
  trans-[3.2.0] known; trans-[2.2.0]: no synthesis found, computed strain ≈ 93 kcal/mol;
  trans-[3.1.0]: not embedded by us (RDKit/MMFF). In,out-bicyclo[4.3.1]decan-10-one is known
  [WINKLER], so the in/out limit moved from sum ≤ 8 to sum ≤ 7.
- ~~**B. Warning text and channel.**~~ Resolved in 0.2: "Impossible ring stereo: atoms a,b",
  in addition to "Ambiguous stereo".
- ~~**C. Cost.**~~ Resolved in 0.2: about 350 lines in `ichister.c` and `runichi4.c`, no
  new data structures.
- **D. Isolated bicycles only.** A bridge whose atoms branch into a further ring ends the
  search, so any ring system with a third ring is not checked at all: steroids, morphinans,
  cages (RS-R4). A cyclopropane trans-fused inside a tricycle (not embedded by us) gets no
  warning; `test_polycycle_not_checked` pins this as an expected failure.
- **E. Merge with Spec 4.** The atropisomers branch also hooks into the end of
  `set_stereo_parity` (`set_atrop_axes_parity`); expect a small conflict there.
- **F. Element scope.** The limits are those of carbon bicycles and apply to every element:
  P (lone pair as exo), Si, S and N⁺ bridgeheads are flagged with them although longer bonds
  relax small bicycles; trans-cyclohexene oxide (partner 6) is not flagged. Metals in a
  bridge are untested.
- **G. Perspective drawings.** Norbornanes drawn in perspective with wedges from both
  bridgeheads to C7 encode in/out and warn (two in mcule_20000). Correct for what is drawn,
  surprising to a chemist. The CI regression set has two more true positives,
  `Stereo-test3.#010` (1,3-dimethylbicyclo[1.1.1]pentane drawn in/out) and a La record of
  `Stereo-test3`.

## 6. Assumptions & dependencies

- Reuses ring perception and parities; needs no new input data and no option.
- RS-R5 touches Spec 2 (allenes), RS-R7 Spec 4 (atropisomers).
- Specs 2–4 share `ichister.c`: their dataset files give identical InChIs with the check.

## 7. Worked examples

Standard options; "before" `dev` `2e23453`, "after" `6cac4d9`. The InChI is the same in
both; only the warning differs.

| input | standard InChI stereo layers | warning before | warning after |
|---|---|---|---|
| `datasets/bicyclononane_in_out.mol` | `/t7-,8-/m0/s1` | Ambiguous stereo: center(s) | + Impossible ring stereo: atoms 2,8 |
| same, atom 8 H flipped | `/t6-,7+,8-` | Ambiguous stereo: center(s); Not chiral | unchanged |
| `trans_bicyclo310.mol` | `/t5-,6-/m0/s1` | none | Impossible ring stereo: atoms 3,5 |
| `cis_bicyclo310.mol` | `/t5-,6+` | none | none |
| `trans_bicyclo410.mol` (known compound) | `/t6-,7-/m0/s1` | none | none |
| `inout_me1_bicyclo321.mol` | `/t8-,9-/m0/s1` | Ambiguous stereo: center(s) | + Impossible ring stereo: atoms 2,6 |
| `inout_bicyclo421.mol` (sum 7) | `/t8-,9-/m0/s1` | none | Impossible ring stereo: atoms 1,6 |
| `inout_bicyclo431.mol` (sum 8, known compound) | `/t9-,10-/m0/s1` | none | none |
| `two_components.mol` | `/t7-,8-;5-,6-/m00/s1` | none | Impossible ring stereo: atoms 9,12; Impossible ring stereo: atoms 3,5 |

## References

- [PAUKSTELIS-KAO] J. V. Paukstelis, J. Kao, "Synthesis of trans-bicyclo[4.1.0]heptanes",
  *J. Am. Chem. Soc.* 1972, 94, 4783. doi:10.1021/ja00768a086
- [GASSMAN] P. G. Gassman, S. M. Bonser, K. Mlinaric-Majerski, "Molecules with twist bent
  bonds. The synthesis, properties, and reactions of trans-bicyclo[4.1.0]hept-3-ene …",
  *J. Am. Chem. Soc.* 1989, 111, 2652.
- [WINKLER] J. D. Winkler, J. P. Hey, P. G. Williard, "Inside-outside stereoisomerism III.
  The synthesis of trans-bicyclo[4.3.1]decan-10-one", *Tetrahedron Lett.* 1988, 29, 4691.
  doi:10.1016/S0040-4039(00)80582-1 ("trans" here is the in/out isomer);
  series: J. D. Winkler et al., *J. Am. Chem. Soc.* 1991, 113, 8839.
- [MANN] G. Mann, "cis- und trans-Bicyclo-(3,2,0)-heptan", *Z. Chem.* 1966, 6, 106.
  doi:10.1002/zfch.19660060306
- Review (not consulted in full): R. W. Alder, S. P. East, "In/Out Isomerism", *Chem. Rev.*
  1996. doi:10.1021/cr940246k

[IUPAC-InChI/InChI#287]: https://github.com/IUPAC-InChI/InChI/issues/287
