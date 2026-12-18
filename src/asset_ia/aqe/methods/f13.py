"""Fiches F13.2 exposées au moteur."""

from asset_ia.aqe.f13 import elasticity
from asset_ia.aqe.spec import MethodSpec, Precondition
from asset_ia.errors import PRECONDITION_FAILED


def _spec(method_id, question, compute, *, preconditions=(), limitations=(), when_not=""):
    return MethodSpec(
        method_id=method_id,
        method_version="0.1",
        family="f13",
        level="N2",
        question=question,
        when_to_use="Estimation d'une élasticité-prix selon l'arbre F13.2.",
        when_not_to_use=when_not or "OLS prix-quantité sur un équilibre (F13-P01).",
        limitations=tuple(limitations),
        alternatives=(),
        implementation_status="verifie",
        preconditions=tuple(preconditions),
        compute=compute,
    )


SPECS = (
    _spec(
        "f13.elasticity.arc",
        "Quelle élasticité-prix d'arc sous variation exogène ?",
        elasticity.compute_arc,
        preconditions=(
            Precondition(
                test_id="f13.identification.exogenous",
                blocking=True,
                failure_code=PRECONDITION_FAILED,
                description="variation exogène requise pour l'estimation directe",
                check=elasticity._require_design("exogenous"),
                alternative="f13.elasticity.iv",
            ),
        ),
        limitations=("Arc : approximation ; choc large → F13-P02.",),
    ),
    _spec(
        "f13.elasticity.iv",
        "Quelle élasticité-prix par instrument valide ?",
        elasticity.compute_iv,
        preconditions=(
            Precondition(
                test_id="f13.identification.iv",
                blocking=True,
                failure_code=PRECONDITION_FAILED,
                description="instrument valide requis",
                check=elasticity._require_design("iv"),
                alternative="f13.elasticity.panel",
            ),
        ),
        limitations=("F10.6 2SLS non branché.",),
        when_not="Sans instrument ; F > 10 seul (F13-P04).",
    ),
    _spec(
        "f13.elasticity.panel",
        "Quelle élasticité-prix en panel à effets fixes ?",
        elasticity.compute_panel,
        preconditions=(
            Precondition(
                test_id="f13.identification.panel",
                blocking=True,
                failure_code=PRECONDITION_FAILED,
                description="panel à effets fixes requis",
                check=elasticity._require_design("panel"),
                alternative="f13.elasticity.unidentified",
            ),
        ),
        limitations=("Panel non branché.",),
    ),
    _spec(
        "f13.elasticity.unidentified",
        "L'élasticité est-elle identifiée ?",
        elasticity.compute_unidentified,
        limitations=("Sans identification : pas de chiffre inventé.",),
    ),
)
