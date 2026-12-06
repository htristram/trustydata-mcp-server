"""La vitrine ne promet plus le bloc complet de `zone_stats` dans `zone_compare`.

Depuis le 2026-12-04, le serveur sert les activités par famille et le détail
par sous-famille à la demande (`activity_families`) ; une comparaison ne porte
les activités et les défaillances que pour les familles nommées.
"""
import json
import pathlib

RACINE = pathlib.Path(__file__).resolve().parent.parent
TEXTES = ["README.md", *sorted(str(p.relative_to(RACINE)) for p in (RACINE / "submissions").glob("*.md"))]


def test_aucun_texte_ne_promet_le_bloc_complet():
    for nom in TEXTES:
        assert "full `zone_stats` block" not in (RACINE / nom).read_text(), nom


def test_le_readme_dit_le_detail_a_la_demande():
    lignes = [l for l in (RACINE / "README.md").read_text().splitlines()
              if l.startswith("| `zone_stats`") or l.startswith("| `zone_compare`")]
    assert len(lignes) == 2
    assert all("on request" in l or "you name" in l for l in lignes)
    assert all("outline" in l and "map" in l for l in lignes)


def test_version_1_11_0():
    for nom in ("server.json", "lhm.plugin.json"):
        assert json.loads((RACINE / nom).read_text())["version"] == "1.11.0", nom


def test_la_carte_interactive_est_annoncee():
    """1.11.0 : la zone s'affiche sur une carte dans Claude et ChatGPT (MCP Apps)."""
    for nom in ("README.md", "submissions/smithery.md"):
        lignes = [l for l in (RACINE / nom).read_text().splitlines()
                  if l.startswith("| `zone_stats`") or l.startswith("| `zone_compare`")]
        assert len(lignes) == 2, nom
        assert all("interactive map in Claude and ChatGPT" in l for l in lignes), nom
