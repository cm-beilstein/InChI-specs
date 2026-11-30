"""Page parts for impossible-ring-stereo/explain.html (IUPAC-InChI/InChI#287, PR #341).

Every string is measured: EXE is the spec's 'new' binary (with the check),
OLD_EXE its 'old' one (dev before the change). Standard options throughout.
"""

import html
import os
import re

import explain
from explain import cli, SPECS, inchi, mark, picture, run_cli, stereo_tail, molblock

DATA = os.path.join(SPECS, "impossible-ring-stereo", "datasets")
WARNING = "Impossible ring stereo"

# Issue #287, bridged-ring example 8: bridgehead C8 carries H9; bond 8 is its wedge
DRAWN_H = "M  V30 8 1 8 9 CFG=1"
FLIPPED_H = "M  V30 8 1 8 9 CFG=3"

# Bicyclo[3.1.0]hexane (cis/trans from a 3D model: trans has no 3D structure)
CIS = "C1C[C@H]2C[C@H]2C1"
TRANS = "C1C[C@H]2C[C@@H]2C1"


def standard(mol):
    """Stereo tail of the standard InChI (no options)."""
    return stereo_tail(inchi(mol, [])[0])


def warn(mol, exe):
    """Warning text of a standard run, '' when none."""
    _, log = run_cli(exe, molblock(mol), [])
    line = next((l for l in log if l.startswith("Warning (")), "")
    return re.sub(r"^Warning \((.*)\) structure #\d+\.?$", r"\1", line)


def issue_287():
    """The #287 molfile for standard InChI: drop the STEABS collection it carries."""
    block = open(os.path.join(DATA, "bicyclononane_in_out.mol")).read()
    return re.sub(r"M  V30 BEGIN COLLECTION\n.*?M  V30 END COLLECTION\n", "", block, flags=re.S)


def bridged():
    """In/out bridgeheads: the drawing from the issue and its feasible twin."""
    block = issue_287()
    flipped = block.replace(DRAWN_H, FLIPPED_H)
    assert flipped != block

    drawn_tail, flipped_tail = standard(block), standard(flipped)
    assert drawn_tail == "/t7-,8-/m0/s1", drawn_tail
    assert flipped_tail == "/t6-,7+,8-", flipped_tail

    old, new = warn(block, explain.OLD_EXE), warn(block, explain.EXE)
    assert old == "Ambiguous stereo: center(s)", old
    assert new == old + "; " + WARNING + ": atoms 2,8", new
    assert WARNING not in warn(flipped, explain.EXE)

    return dict(drawn_pic=picture(block), drawn_tail=mark(drawn_tail),
                drawn_old=html.escape(old), drawn_new=html.escape(new),
                flipped_pic=picture(flipped), flipped_tail=mark(flipped_tail))


def fused():
    """Trans fusion: a cyclopropane cannot be trans-fused to a cyclopentane."""
    cis_tail, trans_tail = standard(CIS), standard(TRANS)
    assert cis_tail == "/t5-,6+", cis_tail
    assert trans_tail == "/t5-,6-/m0/s1", trans_tail

    assert warn(TRANS, explain.OLD_EXE) == ""
    trans_new = warn(TRANS, explain.EXE)
    assert trans_new.startswith(WARNING + ": atoms "), trans_new
    assert warn(CIS, explain.EXE) == ""

    return dict(cis_pic=picture(CIS), cis_tail=mark(cis_tail),
                trans_pic=picture(TRANS), trans_tail=mark(trans_tail),
                trans_new=html.escape(trans_new))


def usage():
    """The #287 drawing on the command line, with and without the check."""
    block = issue_287()
    new = cli(block, [], "bicyclononane_in_out.mol")
    old = cli(block, [], "bicyclononane_in_out.mol", exe=explain.OLD_EXE)
    assert WARNING in new and WARNING not in old, (new, old)
    return dict(use_cli=new, use_cli_old=old)


def parts():
    return dict(**usage(), **bridged(), **fused())
