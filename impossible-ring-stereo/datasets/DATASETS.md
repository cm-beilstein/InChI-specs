# Impossible ring stereo datasets

Molecules used by the [spec](../SPEC.md), its tests and the [explanation page](../explain.html).
The `.mol` files other than `bicyclononane_in_out.mol` are copies of
`INCHI-1-TEST/tests/test_executable/data/github_287/` (branch `feature/287-impossible-ring-stereo`),
written by RDKit from the SMILES below with 2D coordinates and wedges.

"3D" is the independent feasibility check: RDKit embedding with MMFF optimisation, stereo
verified after embedding; for fused rings also the H–C–C–H dihedral at the fusion bond
(cis ≈ 0°, trans ≥ 150°). "none" means our embedding (one seed) found no 3D structure that keeps the drawn stereo; it is not proof. With ETKDG + MMFF94 and seeds 1/7/42 the PR #341 review embedded `bicyclononane_in_out`, `inout_bicyclo421` and `trans_bicyclo220` with stereo kept. The limits rest on the literature, not on embedding.

| File / input | Molecule | Source | 3D | Warns |
|---|---|---|---|---|
| `bicyclononane_in_out.mol` | 9-(methylsulfonyl)-3-oxa-9-azabicyclo[3.3.1]nonan-7-amine, bridgehead H on atom 8 into the cage | issue #287 (bridged-ring example 8); blank title line restored | none | yes, atoms 2,8 |
| same file, bond 8 `CFG=1` → `CFG=3` | same, both bridgehead H outside | issue #287 | ok | no |
| `inout_bicyclo321.mol` | `C1C[C@H]2CC[C@H](C1)C2`, in/out bicyclo[3.2.1]octane | constructed | none | yes |
| `outout_bicyclo321.mol` | `C1C[C@@H]2CC[C@H](C1)C2` | constructed | ok | no |
| `inout_me_norbornane.mol` | in/out 2-methylbicyclo[2.2.1]heptane | constructed | none | yes |
| `outout_me_norbornane.mol` | out/out 2-methylbicyclo[2.2.1]heptane | constructed | ok | no |
| `inout_me_bco222.mol` | in/out 2-methylbicyclo[2.2.2]octane | constructed | none | yes |
| `outout_me_bco222.mol` | out/out 2-methylbicyclo[2.2.2]octane | constructed | ok | no |
| `inout_me1_bicyclo321.mol` | in/out 1-methylbicyclo[3.2.1]octane (methyl and H bridgeheads) | constructed | none | yes |
| `outout_me1_bicyclo321.mol` | out/out 1-methylbicyclo[3.2.1]octane | constructed | ok | no |
| `inout_bicyclo421.mol` | `C1CC[C@H]2CC[C@H](C1)C2`, in/out bicyclo[4.2.1]nonane, bridge sum 7 | constructed | +70 kcal/mol | yes |
| `inout_bicyclo431.mol` | `C1CC[C@H]2CCC[C@H](C1)C2`, in/out bicyclo[4.3.1]decane, bridge sum 8 | constructed; ketone known (Winkler 1988) | +42 kcal/mol | no: known compound |
| `inout_norbornane.mol` | norbornane, both bridgehead H wedged the same way (methyl removed from `inout_me_norbornane.mol`) | constructed | none | yes |
| `outout_norbornane.mol` | norbornane, out/out wedges | constructed | ok | no |
| `two_components.mol` | trans-bicyclo[3.1.0]hexane + in/out bicyclo[3.2.1]octane in one file | constructed | none | yes, both listed |
| `limit_tricycle.mol` | `C1C[C@@H]2CC[C@H]3C[C@@H]3[C@@H]2C1`, cyclopropane trans-fused in a tricycle | constructed | none | no: limitation, polycycles not checked |
| `inout_bicyclo432.mol` | `C1CC[C@H]2CCC[C@H](C1)CC2`, in/out bicyclo[4.3.2]undecane, bridge sum 9 | constructed | ok (+37 kcal/mol) | no: above the limit |
| `trans_bicyclo310.mol` | `C1C[C@H]2C[C@@H]2C1`, trans-bicyclo[3.1.0]hexane | constructed | none | yes |
| `cis_bicyclo310.mol` | `C1C[C@H]2C[C@H]2C1` | constructed | ok | no |
| `trans_bicyclo410.mol` | `C1CC[C@H]2C[C@@H]2C1`, trans-bicyclo[4.1.0]heptane | constructed | ok (+29 kcal/mol, HCCH 160°) | no: known compound |
| `cis_bicyclo410.mol` | `C1CC[C@H]2C[C@H]2C1`, norcarane | constructed | ok | no |
| `trans_me1_bicyclo410.mol` | trans-1-methylbicyclo[4.1.0]heptane | constructed | ok | no |
| `cis_me1_bicyclo410.mol` | cis-1-methylbicyclo[4.1.0]heptane | constructed | ok | no |
| `trans_bicyclo510.mol` | trans-bicyclo[5.1.0]octane | constructed | ok | no |
| `trans_bicyclo220.mol` | trans-bicyclo[2.2.0]hexane | constructed | none | yes |
| `cis_bicyclo220.mol` | cis-bicyclo[2.2.0]hexane | constructed | ok | no |
| `trans_bicyclo320.mol` | trans-bicyclo[3.2.0]heptane | constructed | ok (+20 kcal/mol) | no: known |
| `trans_decalin.mol` | trans-decalin | constructed | ok | no |
| `inout_bicyclo321_3d.mol` | in/out bicyclo[3.2.1]octane, 3D with explicit H: MMFF out/out geometry, one bridgehead H reflected through its carbon into the cage | constructed (PR #341 review) | n/a | yes, plus Ambiguous stereo |
| `outout_bicyclo321_3d.mol` | out/out bicyclo[3.2.1]octane, 3D with explicit H (MMFF) | constructed | ok | no |
| `ambiguous_second.mol` | 8,8-diethyl in/out bicyclo[3.2.1]octane + trans-bicyclo[3.1.0]hexane carrying a CFClBr group drawn with three wedges (ambiguous centre) | constructed (PR #341 review): the ambiguous warning lands between the two components | none | yes, label repeated per component |

The bicyclo[2.2.0] SMILES are easy to misread (`@`/`@@` across ring-closure digits): the
labels follow the measured dihedral, not the SMILES at first sight.
