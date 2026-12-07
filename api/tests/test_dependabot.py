"""Chaque refus de Dependabot est-il voulu — et tient-il encore à sa cause ?

`.claude/rules/taille-pr.md`, « Refuser une PR de bot sans laisser d'état hors du dépôt » : un
refus s'écrit en règle `ignore` de `.github/dependabot.yml`, jamais en fermeture à la main ni en
`@dependabot ignore`, qui mémorisent un refus côté forge, invisible. Deux gardes :

- la liste des règles est **figée** : une règle ajoutée, retirée ou élargie est une décision, pas
  une retouche ;
- chaque règle tient à une **cause lue là où elle vit**, avec l'analyseur de versions de Python
  (`packaging`) : la version épinglée n'est pas refusée, la suivante l'est. Le jour où l'épingle
  monte, la règle refuserait ce que le projet a choisi — ou figerait à jamais l'empreinte — et ce
  garde rougit pour qu'un humain la réexamine.
"""

from collections.abc import Callable
from typing import Any

import pytest
from conftest import COMPOSE, PYTHON_VERSION, RACINE, document_yaml, nom_et_tag
from packaging.specifiers import SpecifierSet
from packaging.version import Version

DEPENDABOT = RACINE / ".github" / "dependabot.yml"

REFUS_ATTENDUS = [
    ("docker", "/api", {"dependency-name": "python", "versions": [">=3.14"]}),
    ("docker-compose", "/infra", {"dependency-name": "postgres", "versions": [">=18"]}),
]
"""Les règles `ignore` voulues, par écosystème et répertoire — décidées le 07/12/2026."""


def _refus() -> list[tuple[str, str, dict[str, Any]]]:
    """Chaque règle `ignore` de la configuration, avec son écosystème et son répertoire."""
    return [
        (maj["package-ecosystem"], maj["directory"], regle)
        for maj in document_yaml(DEPENDABOT)["updates"]
        for regle in maj.get("ignore") or []
    ]


def _python_epingle() -> Version:
    """La version que choisit `api/.python-version` — `test_images.py` y tient le Dockerfile."""
    return Version(PYTHON_VERSION.read_text(encoding="utf-8").strip())


def _postgres_epingle() -> Version:
    """Le tag `postgres` du compose, celui que suit le bot ; `test_images.py` y tient la CI."""
    return Version(nom_et_tag(document_yaml(COMPOSE)["services"]["postgres"]["image"])[1])


CAUSES: dict[str, tuple[Callable[[], Version], Callable[[Version], Version]]] = {
    "python": (_python_epingle, lambda v: Version(f"{v.major}.{v.minor + 1}")),
    "postgres": (_postgres_epingle, lambda v: Version(f"{v.major + 1}")),
}
"""Par dépendance refusée : la lecture de sa cause, et la première version à refuser."""


def test_la_liste_des_refus_est_figee() -> None:
    """Égalité stricte : une liste vide, une règle en plus ou élargie est un rouge."""
    assert _refus() == REFUS_ATTENDUS, "les règles `ignore` de dependabot.yml ont changé"


@pytest.mark.parametrize(
    "regle", [regle for _, _, regle in _refus()], ids=lambda r: r["dependency-name"]
)
def test_chaque_refus_tient_a_sa_cause(regle: dict[str, Any]) -> None:
    """La version épinglée passe, la suivante est refusée — une règle sans cause connue rougit."""
    nom = regle["dependency-name"]
    epingle, suivante = CAUSES[nom]
    version = epingle()
    premiere_refusee = suivante(version)
    plages = [SpecifierSet(plage) for plage in regle["versions"]]

    def refusee(candidate: Version) -> bool:
        return any(candidate in plage for plage in plages)

    assert not refusee(version), (
        f"la cause du refus de {nom} est tombée : {version} est épinglée et refusée — "
        "réexaminer la règle `ignore`"
    )
    assert refusee(premiere_refusee), f"le refus de {nom} ne couvre plus {premiere_refusee}"
