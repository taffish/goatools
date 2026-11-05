"""Offline 1.6.9 behavior: paired ontology formats, corrections, diagnostics and API spelling."""
import io
import json
import math
from pathlib import Path
import subprocess
import sys
import tempfile

from goatools.anno.update_association import clean_anno
from goatools.go_enrichment import GOEnrichmentStudy
from goatools.gosubdag.gosubdag import GoSubDag
from goatools.multiple_testing import HolmBonferroni, Sidak
from goatools.obo_parser import GODag


def run():
    # Holm must be monotone in sorted order and Sidak must retain tiny probabilities.
    assert list(HolmBonferroni([0.04, 0.03]).corrected_pvals) == [0.06, 0.06]
    adjusted = Sidak([1e-20, 0.4]).corrected_pvals
    assert math.isclose(adjusted[0], 2e-20, rel_tol=1e-12) and math.isclose(adjusted[1], 0.64)
    with tempfile.TemporaryDirectory(prefix="goatools169-") as tmp:
        root = Path(tmp)
        obo, js = root / "tiny.obo", root / "tiny graph.json"
        ids = ["GO:0008150", "GO:0000001"]
        labels = ["biological_process", "sample child"]
        iri = lambda x: "http://purl.obolibrary.org/obo/" + x.replace(":", "_")
        props = [{"pred": "http://www.geneontology.org/formats/oboInOwl#hasOBONamespace",
                  "val": "biological_process"}]
        obo.write_text("format-version: 1.2\n\n" + "\n".join(
            f"[Term]\nid: {gid}\nname: {label}\nnamespace: biological_process\n"
            + ("is_a: " + ids[0] + "\n" if i else "")
            for i, (gid, label) in enumerate(zip(ids, labels))))
        js.write_text(json.dumps({"graphs": [{"id": iri("GO"), "meta": {},
                "nodes": [{"type": "CLASS", "id": iri(g), "lbl": n,
                           "meta": {"basicPropertyValues": props}} for g, n in zip(ids, labels)],
                "edges": [{"sub": iri(ids[1]), "pred": "is_a", "obj": iri(ids[0])}]}]}))
        a, b = [GODag(str(path), prt=None) for path in (obo, js)]
        assert set(a) == set(b) == set(ids)
        for g in ids:
            assert (a[g].namespace,a[g].name,a[g].get_all_parents()) == (b[g].namespace,b[g].name,b[g].get_all_parents())
        assert b[ids[1]].get_all_parents() == {ids[0]}
        cleaned, _, missing = clean_anno({"P1":{"", ids[1], "GO:9999999"}}, b, prt=io.StringIO())
        assert cleaned == {"P1":{ids[1]}} and missing == {"GO:9999999"}
        bad_options = [(lambda: GoSubDag([ids[1]], b, relationship=True, prt=None), "relationships"),
                       (lambda: GOEnrichmentStudy(["P1"], {"P1":{ids[1]}}, b, method=["holm"], log=None), "methods")]
        for fn, suggestion in bad_options:
            try:
                fn()
            except TypeError as err:
                assert suggestion in str(err), err
            else:
                raise AssertionError("misspelled keyword was accepted")
        (root/"study").write_text("X1\n"); (root/"population").write_text("X1\nX2\n")
        (root/"assoc").write_text("P1\tGO:0000001\nP2\tGO:0008150\n")
        bad = subprocess.run([sys.executable, "-m", "goatools", "find_enrichment", "study", "population",
                              "assoc", "--annofmt=id2gos", "--obo="+str(js), "--outfile=result.tsv"],
                             cwd=root, capture_output=True, text=True, timeout=40)
        message = " ".join((bad.stdout+bad.stderr).split())
        assert bad.returncode==1 and "must match the annotation IDs" in message and "P1" in message and "X1" in message, message
        assert not (root/"result.tsv").exists()
    print("GOATOOLS_169_JSON_CORRECTIONS_DIAGNOSTICS_PASS")


if __name__ == "__main__":
    run()
