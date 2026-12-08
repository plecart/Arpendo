"""Tests du bilan chiffré d'une session (`.claude/skills/cycle-pr/scripts/bilan-session.py`).

Le harnais peut laisser illisible un fichier qu'il écrit à côté d'un transcript : sur la PR #146,
le `.meta.json` d'un sous-agent faisait 482 octets, tous `\\x00`, et le `.jsonl` du même
sous-agent finissait par 5 205 `\\x00` sans fin de ligne (mesuré le 2026-12-08). Le bilan
plantait sur le premier. Un fichier illisible se lit désormais comme absent.

Toute lecture JSON du script passe par `json_object` — chaque ligne d'un transcript (`records`)
et le `.meta.json` d'un sous-agent (`metadata`) : chaque forme de `UNREADABLE` passe par l'un et
l'autre, et le dernier test recompte les appels à `json.load(s)` à chaque exécution.
"""

import ast
import importlib.util
import json
from pathlib import Path
from types import ModuleType
from typing import Any

import pytest
from conftest import REPOSITORY_ROOT

SCRIPT = REPOSITORY_ROOT / ".claude" / "skills" / "cycle-pr" / "scripts" / "bilan-session.py"

UNREADABLE = {
    "vide": b"",
    "blancs": b" \r\n",
    "rempli de NUL": b"\x00" * 482,
    "tronque": b'{"agentType": "relec',
    "coupe dans un caractere": '{"description": "é'.encode()[:-1],
    "null": b"null",
    "liste": b'["relecteur"]',
}

META = {"agentType": "relecteur", "description": "Relecture du bloc 1", "toolUseId": "toolu_1"}
RECORD = {"type": "user", "timestamp": "2026-12-07T23:43:49.476Z", "message": {"content": "brief"}}


def load_script() -> ModuleType:
    """Le script, importé par son chemin : son nom porte un tiret."""
    spec = importlib.util.spec_from_file_location("bilan_session", SCRIPT)
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


bilan = load_script()


def line(record: dict[str, Any]) -> bytes:
    return (json.dumps(record) + "\n").encode()


def one_subagent(root: Path, meta: bytes | None, transcript: bytes) -> Any:
    """Le seul sous-agent d'une session dont il porte ce `.meta.json` — aucun si `None` — et ce
    transcript."""
    folder = root / "session" / "subagents"
    folder.mkdir(parents=True)
    if meta is not None:
        (folder / "agent-a1.meta.json").write_bytes(meta)
    (folder / "agent-a1.jsonl").write_bytes(transcript)
    [agent] = bilan.subagents([root / "session.jsonl"])
    return agent


@pytest.mark.parametrize(
    "content", [*UNREADABLE.values(), None], ids=[*UNREADABLE.keys(), "absent"]
)
def test_un_meta_illisible_se_lit_comme_absent(tmp_path: Path, content: bytes | None) -> None:
    agent = one_subagent(tmp_path, content, line(RECORD))

    assert (agent.role, agent.name, agent.launcher, len(agent.contacts)) == ("", "agent-a1", "", 1)


@pytest.mark.parametrize("content", UNREADABLE.values(), ids=UNREADABLE.keys())
def test_une_ligne_illisible_de_transcript_s_ecarte(tmp_path: Path, content: bytes) -> None:
    agent = one_subagent(tmp_path, json.dumps(META).encode(), line(RECORD) + content)

    assert (agent.role, agent.name, agent.launcher, len(agent.contacts)) == (
        "relecteur",
        "Relecture du bloc 1",
        "toolu_1",
        1,
    )


def test_toute_lecture_json_du_script_passe_par_json_object() -> None:
    """Les appels à `json.load(s)` du script, recomptés : tous dans `json_object`, que les deux
    tests ci-dessus éprouvent par `records` et `metadata`."""

    def json_reads(node: ast.AST) -> int:
        return sum(
            isinstance(call, ast.Call) and ast.unparse(call.func) in {"json.load", "json.loads"}
            for call in ast.walk(node)
        )

    tree = ast.parse(SCRIPT.read_text(encoding="utf-8"))
    helper = next(
        node
        for node in ast.walk(tree)
        if isinstance(node, ast.FunctionDef) and node.name == "json_object"
    )

    assert json_reads(tree) == json_reads(helper) == 1
