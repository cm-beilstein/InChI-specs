# Spec 2 — Allenes (axial chirality of cumulated double bonds)

| | |
|---|---|
| **Doc version** | 0.11 |
| **Date** | 2026-11-27 |
| **Status** | draft |
| **Author** | C. Müller |
| **Reviewers** | TBD (InChI Trust / project 2019-017-2-800 TG) |
| **Requirement prefix** | `AL-` |
| **Readiness** | ready with open points — slide-21 molecule missing, confirmed 2026-11-23 |
| **Kick-off documents** | [`docs/stereochemistry/`](../docs/stereochemistry/) |
| **Change history** | 0.1 (2026-07-09) — initial spec; verified against `dev`. 0.2 (2026-07-10) — consolidated: merged normative MUSTs into §2, requirements/gates/NFRs into one table (§4). 0.3 (2026-07-10) — readability pass: added At-a-glance, split requirements from gates, tightened prose. 0.4 (2026-10-08) — implemented on `feature/allenes` (from `feature/enh-stereo-hardening`): AL-R3 single stereobond (under `-EnhancedStereochemistry` only), AL-R7 test suite `test_allenes` (gates A1–A6). AL-R4–R6 measured to work without code change. Fixed: A1 STEABS names the *central* atom; `1B` prefix whenever the option is on; undefined axis is omitted, not `?`; collection membership keys on the central atom; line references replaced by function names. 0.5 (2026-10-09) — `-EnhancedStereochemistry` is now the only switch (`-Atropisomers` removed, Spec 4 0.5). A group on a terminal atom lost `/s` (`/t2-/m0`): fixed with Spec 1 ES-R32 (`072d35c`; on `feature/allenes` as `f6fc3ef`), gated by `group_on_terminal_atom_is_ignored`. 0.6 (2026-10-23) — Spec 1 ES-R33 (a group holding every centre of a meso component is ignored) on `feature/allenes` as `5dcf7f0`. Measured on hepta-3,4-diene-2,6-diol: applies with an allene axis in the component; an undefined axis (`3?`) does not count as a centre. New open question: a defined axis between enantiomorphic ends (§5). 0.7 (2026-10-23) — measured for Spec 1 §5.U (chiral-flag business rule): an allene axis reads the flag like a tetrahedral centre. No code change. 0.8 (2026-11-23) — AL-R8 measured: [4]cumulene enantiomers and [5]cumulene E/Z isomers each get one InChI (standard and enhanced); [3]cumulene E/Z is encoded. [CUMUL] added as background; dataset `cumulenes.sdf`, examples, explain section "Longer chains". No code change. 0.9 (2026-11-23) — reviewer feedback (A. Yerin, 2026-11-19) and AL-R8 implemented: with `-EnhancedStereochemistry` cumulene stereo reaches five double bonds (`f61dbdc`, `TG_FLAG_LONG_CUMULENE`): [4]cumulene `/t` on the central atom, [5]cumulene `/b`; standard InChI unchanged (`MAX_CUMULENE_LEN_STD=2`). Test for two opposite wedges at one end added. Explain section "Longer chains" and examples 132–135 updated. 0.10 (2026-11-23) — [REVIEW-AY] item 5 measured: his image is an allene drawn bent at the central atom, not two same-direction wedges. Defined, same InChI as the linear drawing; gate A8 (`bent_drawing_keeps_axis`, `70397f0`). New open issue: the result depends on where the middle atom is drawn. No code change. 0.11 (2026-11-27) — `70397f0` merged into `atropisomers` (`d65f3fa`) and PR #251 (`feature/enh-stereo-hardening`). Test-only; no output change. |

> Normative keywords (MUST/SHOULD/MAY) per [RFC 2119](../README.md#requirement-conventions-normative);
> shared glossary and conventions in the [README](../README.md).

## At a glance

- ✅ **Works:** classic allene & odd-cumulene axial chirality — geometric parity, `/t` emission,
  `/m` enantiomer inversion, isotopic/0D paths; single stereobond (enhanced only); enhanced
  OR/AND grouping on the axis; test suite `test_allenes` (A1–A8).
- ✅ **Longer cumulenes** (AL-R8, `f61dbdc`): up to five double bonds with `-EnhancedStereochemistry`.
- ❌ **Missing:** the A-big stress gate.
- ▶ **Next:** nothing blocking; AL-R8 only if the TG wants longer cumulenes.

**Feature:** recognise and encode the axial chirality of allenes (`X=C=C=Y`) and odd cumulenes,
plus two enhancement asks — (a) accept a **single** stereobond, and (b) support **enhanced
OR/AND** mixtures on the allene axis. · **Branch:** `dev` · **Sources:** [DECK] slides 13–22,
[ATROP] (allene analogy), [CHARTER] ("support of longer allenes"), [CUMUL] (background on
longer cumulenes).

---

## 1. Problem

An allene (`abC=C=Ccd`) is axially chiral — its two ends sit in perpendicular planes, so the
axis carries a handedness. InChI already models this. **Two gaps remain** ([DECK]):

1. **Single stereobond.** IUPAC accepts an allene drawn with a wedge on only *one* terminal.
   Per [ATROP], InChI does **not** recognise these today (e.g. `InChI=1S/C3H2Br2/c4-2-1-3-5/h2-3H`
   for what should be a chiral draw).
2. **Enhanced OR/AND.** The ESR "or"/"and" mixture concept extends to allene axes — a
   pure-but-unknown axis (`/s2`) or a racemic axis (`/s3`), grouped like tetrahedral centres.

## 2. Target behaviour & normative rules

From [DECK] slides 15–22. Allenes reuse the **tetrahedral encoding** — no new layer: the axial
parity is emitted as a `/t` entry on the central `sp` atom, and enhanced OR/AND grouping reuses
the `/s` grammar of [Spec 1 §6](../enhanced-stereo/SPEC.md#6-normative-grammar-s-layer). The
rules below are normative (each **MUST**).

- **`/t` on the central atom.** An allene/odd-cumulene axis with defined geometry **MUST**
  contribute exactly one `/t` entry on its central `sp` atom; an even cumulene / plain double
  bond **MUST NOT**. Example: `InChI=1B/C4H3BrClF/c1-3(6)2-4(5)7/h1H3/t2-/m1/s1` (slide 15).
- **Absolute axis (pure known).** Output **MUST** be identical to standard InChI apart from the
  `1B` prefix — "in case of *abs axial enhanced stereochemistry* use the standard InChI
  representation" (slide 18).
- **Group membership.** A STEABS/STEREL/STERAC collection names the axis by its **central**
  atom (as the deck does). A terminal atom is not a stereocentre and is ignored like any other
  non-centre ([Spec 1](../enhanced-stereo/SPEC.md) ES-R26); the axis then counts as ungrouped.
- **Pure-but-unknown (OR).** `…/t2-/s2`, analogous to tetrahedral OR#; multiple OR axes ordered
  ascending, grouped `2(…)` when combined with other classes (slide 19). The central atom
  **MUST** be placed in an `/s2` group per Spec 1 rules.
- **Racemic (AND).** `…/t2-/s3`, analogous to tetrahedral AND# (slide 20); central atom in an
  `/s3` group.
- **Combined allene + tetrahedral.** Follow the tetrahedral-centre grouping, the allene's
  central atom participating as an ordinary `/t` centre, e.g. `…/t2-,3-/m1/s1(3)2(2)` (slide 22).
- **Single stereobond.** With `-EnhancedStereochemistry`, a wedge at one terminal (other end
  flat) **MUST** define the axis, per IUPAC: the flat end lies in the drawing plane, the wedged
  end perpendicular to it. Standard InChI **MUST** stay unchanged (no axis), per the
  backward-compatibility invariant.
- **Undefined geometry.** An axis with `|triple_prod| < MIN_DOT_PROD` **MUST NOT** get a
  defined parity; it is rendered `?` or omitted by InChI's usual undefined-stereo rules
  (omitted when it is the only stereo element).

**Invariants (all MUST, mostly already met — see §3):**
- *Numbering invariance* — axial parity computed via triple product, independent of input atom
  order (met: `triple_prod_char`).
- *Backward compatibility* — classic allene InChIs MUST NOT change; enhancement is additive.
- *No false positives* — a lone decorative wedge MUST NOT fabricate an axis; single-stereobond
  support (AL-R3) MUST preserve this via the `MIN_DOT_PROD` discipline.
- *Rotamer invariance* — two conformers of one enantiomer MUST yield identical InChI (gate A2).

## 3. Current implementation (branch `feature/allenes`)

Constants (`extr_ct.h`): `MAX_CUMULENE_LEN=2`, `BOND_CHAIN_LEN`, `IS_ALLENE_CHAIN` (odd chain ⇒
axial centre on middle atom), `MIN_DOT_PROD=50`. References are by function name; line numbers
rot.

| Capability | Location | State |
|-----------|----------|-------|
| Terminal/middle atom eligibility | `ichister.c` `bCanAtomBeMiddleAllene`, `bCanAtomBeTerminalAllene` (C/Si/Ge, neutral, non-radical) | ✅ |
| Chain walking + accept filter | `ichister.c` `set_stereo_bonds_parity` (`chain_length<=MAX_CUMULENE_LEN`, one stereo bond, no alt bonds) | ✅ |
| Half-bond geometry → `z_dir` (incl. wedge→z) | `ichister.c` `half_stereo_bond_parity` | ✅ |
| Axial parity via triple product | `set_stereo_bonds_parity` (odd chain → `triple_prod_char`; even → dot product; `MIN_DOT_PROD` threshold) | ✅ numbering-invariant |
| Single stereobond | `ichister.c` `allene_one_wedge_z`, enabled by `PES_BIT_ALLENE_ONE_WEDGE` ← `TG_FLAG_ALLENE_ONE_WEDGE` ← `-EnhancedStereochemistry` | ✅ enhanced only |
| Emit on central atom in `/t` | `ichimak2.c` `Copy2StereoBondOrAllene` | ✅ |
| Enantiomer inversion (`/m`) | `ichicans.c` (`if (cumulene_len % 2)` invert smaller-numbered atom) | ✅ |
| Enhanced OR/AND on the axis | Spec 1 path unchanged (`strutil.c` `lookup_stereo_centre`, `invert_parities`, `absolute_centres`); the central atom is an ordinary `/t` centre | ✅ no code change |
| 0D (molfile parity) + isotopic paths | `FixSb0DParities`, `save_a_stereo_bond` | ✅ |

**Single stereobond.** A lone 2D wedge tilts the wedged end's plane normal by ~45°, which
leaves `|triple_prod|` ≈ 44 for an ideal 120° drawing, under `MIN_DOT_PROD`. With the option
on, when exactly one end is flat and both ends are 2D (atom and neighbours at z = 0, no 0D
parity), `allene_one_wedge_z` replaces the wedged end's normal by its in-plane part
perpendicular to the axis (floor `ALLENE_MIN_TILT=20` of 100). Only the magnitude changes;
the sign is the one the triple product already had. No false positives: both ends flat →
unchanged (undefined); both wedged → unchanged (a contradictory pair stays undefined); a wedge
collinear with the axis → below the floor; plain double bonds use the dot product and are not
touched; 3D input keeps its coordinates.

## 4. Requirements

Priority is MoSCoW. **Won't (this spec):** spiranes and other axial-chirality classes.

| ID | Requirement | Priority | Status |
|----|-------------|----------|--------|
| AL-R1 | Classic allene/odd-cumulene detection + parity | Must | ✅ gated by A1, A2 |
| AL-R2 | Emit on central atom in `/t`; `/m` inversion | Must | ✅ gated by A1 |
| AL-R7 | Dedicated allene test suite (parity, rotamer, round-trip) | Must | ✅ `test_allenes.cpp`, 11 tests |
| AL-R3 | Single-stereobond recognition (shared: atropisomers AT-R9) | Should | ✅ enhanced only, gated by A3 |
| AL-R4 | Enhanced OR (`/s2`) on allene axis | Should | ✅ gated by A4 |
| AL-R5 | Enhanced AND (`/s3`) on allene axis | Should | ✅ gated by A5 |
| AL-R6 | Combined allene + tetrahedral grouping (reuse `/t`+`/s`) | Should | ✅ gated by A6 |
| AL-R8 | Cumulenes up to five double bonds (enhanced only; standard stays at three) | Could | ✅ (f61dbdc) |

### Gates

All in `INCHI-1-TEST/tests/test_unit/test_allenes.cpp`; molecules from [DECK] slides 15–22
(see [datasets/DATASETS.md](datasets/DATASETS.md)).

- **A1** — Ra/Sa pair → `/t2-/m1/s1` vs `/t2-/m0/s1`, standard and `1B`. ✅
- **A2** — rotated drawings and reversed atom numbering → identical InChI. ✅
- **A3** — single wedge at either terminal, up or down → defined `/t2-/m{0,1}/s1` under the
  option; standard unchanged (no `/t`). Rotated draw identical. ✅
- **A4** — `STEREL1 ATOMS=(1 1)` (central) → `/t2-/s2`, either enantiomer draw, also one-wedge. ✅
- **A5** — `STERAC1 ATOMS=(1 1)` → `/t2-/s3`. ✅
- **A6** — allene + tetrahedral, all three deck strings reproduced exactly. ✅
- Undefined: both ends flat, or two contradicting wedges → no `/t`. ✅
- **Terminal-atom group** — `STERAC1`/`STEREL1` on a terminal atom is ignored: `/t2-/m1/s1`, as without it (`group_on_terminal_atom_is_ignored`; `/s` was lost before `072d35c`). ✅

- **A7** — longer cumulenes (`long_cumulenes_enhanced_only`): with the option [4]cumulene pair → `/t7-/m1`/`/m0`, [5]cumulene pair → `/b4-3-`/`+`; standard InChI unchanged; [6]cumulene stays without stereo. Two opposite wedges at one end (`opposite_wedges_at_one_end`) = one wedge there. ✅ (`f61dbdc`)
- **A8** — allene drawn bent at the central atom, 120° ([REVIEW-AY] image 4; wedge and hash at one end, other end flat) → `InChI=1S/C5H8O2/c1-4(6)3-5(2)7/h6-7H,1-2H3/t3-/m1/s1`, identical to the linear drawing (`bent_drawing_keeps_axis`). ✅ (`70397f0`)

## 5. Open issues / risks

- **Resolved — single-bond threshold interplay.** The threshold is not lowered; the geometry
  is reinterpreted only for the one-flat-one-wedged 2D case (§3).
- **Resolved — enhanced-on-`/t` reuse.** Works unchanged when the collection names the central
  atom; a terminal atom is ignored (§2, user decision 2026-10-08: document, do not map). Until
  0.5 "ignored" also dropped `/s` (`/t2-/m0`); fixed with Spec 1 ES-R32.
- **Resolved — meso components (Spec 1 ES-R33).** The allene axis is an ordinary `/t` entry, so
  standard InChI's meso decision includes it. Hepta-3,4-diene-2,6-diol, (2R,6S), axis drawn
  flat: `/t3?,6-,7+` with no group, with `STERAC1` and with `STEREL1` over C2, C4, C6
  (before: `/s3`, `/s2`). Chiral drawings keep their group (`/t3?,6-,7-/s3`).
- **Pseudo-asymmetric axis? (unverified).** The same diol with (2R,6S) and a *defined* axis gives
  `/t3-,6-,7+/m0/s1` in standard InChI, i.e. chiral. An X-CH=C=CH-X allene whose ends are mirror
  images should have a pseudo-asymmetric axis and be achiral (like a tetrahedral r/s centre).
  If so, standard InChI's allene parity misses this case, and ES-R33 cannot apply because the
  meso decision says chiral. To be checked against a 3D model or CIP software.
- **Chiral flag (Spec 1 §5.U, undecided).** The deck allene with chiral flag 0 and no
  collections: `/t2-/m0/s1` with `-EnhancedStereochemistry` (flag ignored), `/t2-/s2` with
  `-SUCF` added, exactly like a tetrahedral centre. Whatever rule Spec 1 adopts applies here.
- **Resolved in 0.9 — cumulene length (AL-R8).** Measured in 0.8 (table below, before the
  change): standard and enhanced InChI stopped at three double bonds. [REVIEW-AY] asked for at
  least five ("one may need to refer to specific stereoisomers for long allenes"). Now
  `MAX_CUMULENE_LEN=4` with `-EnhancedStereochemistry` (`PES_BIT_LONG_CUMULENE`), 2 otherwise:

  | Chain | Standard InChI | `-EnhancedStereochemistry` |
  |---|---|---|
  | [2] allene, axis | `/t5-/m0`, `/m1` | same |
  | [3]cumulene, E/Z | `/b4-3-`, `/b4-3+` | same |
  | [4]cumulene, axis | no stereo, one InChI | `/t7-/m1`, `/t7-/m0` (central atom) |
  | [5]cumulene, E/Z | no stereo, one InChI | `/b4-3-`, `/b4-3+` |
  | [6]cumulene | no stereo | no stereo |

  The odd/even chain code (`Copy2StereoBondOrAllene`, `InvertStereo`) needed no change.
  Standard InChI and AuxInfo unchanged on all fixtures, examples, `InChI_TestSet_ext`, mcule
  20k; InChI→structure self-check clean for [4]/[5]. A 2D drawing with wedges at both ends
  must tilt both ends the same way for the layout used: an up/down pair in a centrosymmetric
  layout describes coplanar ends and is undefined (explain page, "ignored" entry now a
  [6]cumulene). [CUMUL] barriers (from a summary, unchecked) suggest isomers of long chains
  interconvert quickly; per [REVIEW-AY] that does not stop a chemist from naming one.
- **Reviewer feedback [REVIEW-AY] (A. Yerin, 2026-11-19).** (1) single wedge: works. (2) two
  opposite wedges at one end, the strictest drawing: works, now tested (A7). (3) example 44
  (AND label on an end atom) was built by hand for the edge case; his MDL Draw 25.1 always puts
  the label on the central atom, which is what InChI reads. (4) longer allenes: done (above).
  (5) "wrong arrangement", should InChI treat it as undefined? His image (a ChemSketch EMF,
  rendered here) is HO(CH3)C=C=C(OH)CH3 with the central atom drawn at 120°, wedge and hash at
  one end. Answer: no. The middle atom carries no stereo, the end wedges define the axis, and
  the InChI equals the linear drawing's (A8). IUPAC 2006 ST-1.6 draws every cumulene linear
  but rules out only wedges at both ends and a wedge beside a plain bond at one end; ST-0.1
  reads 170–190° as linear, so the drawing is poor style, not ambiguous.
- **Result depends on the middle atom's position (open).** Same molecule, only C2 moved
  (C1–C2–C3 angle; side relative to the C1···C3 line):

  | C2 drawn | Result | Warning |
  |---|---|---|
  | on the line, 180° | `/t3-/m1/s1` | — |
  | 120°, below (his image) | `/t3-/m1/s1` | — |
  | 73°, below | `/t3-/m1/s1` | — |
  | 64°, below | no `/t` | Omitted undefined stereo |
  | 120°, above | `/t3-/m1/s1` | Ambiguous stereo |
  | 47°, above | `/t3-/m1/s1` | Ambiguous stereo |

  The end substituents do not move, so the axis should not change. Cause not traced;
  suspect: the 2D-to-3D wedge reading at each end uses all its neighbours, C2 included.
- **A-big** (slide 21) not materialised: no molfile available.

## 6. Assumptions & dependencies

- **A-1** Handedness comes from 2D wedge codes or 3D coordinates via `half_stereo_bond_parity`.
- **A-2** "Single stereobond" support (AL-R3) assumes IUPAC accepts a one-wedge allene as
  configuration-defining (slide 15); gated behind `-EnhancedStereochemistry` so standard InChI
  does not depend on it.
- **D-1** Depends on the allene parity primitives (`half_stereo_bond_parity`,
  `triple_prod_char`) — reuse verbatim; **no new vector maths** (also an atropisomer dep).
- **D-2** Enhanced OR/AND depends on Spec 1's `/s` grouping (`ES-R2..R5`) and on the STEREL/
  STERAC parser tolerating an allene central/terminal atom as a group member.
