"""Check skill and template links and the synthetic corpus without a model."""

import argparse
import json
import re
from pathlib import Path

from measure import PACKAGE, WORKFLOWS


NAMES = {f"vault-{workflow}" for workflow in (*WORKFLOWS, "openchamber")}
FIXTURE = Path(__file__).with_name("fixture")


def check_skills(root):
    skills = {path.parent.name: path for path in root.glob("vault-*/SKILL.md")}
    assert skills.keys() == NAMES, skills.keys()
    for name, skill in skills.items():
        frontmatter, _ = skill.read_text(encoding="utf-8").split("---", 2)[1:]
        assert re.search(rf"^name: {name}$", frontmatter, re.M), skill
        description = re.search(r"^description: (.+)$", frontmatter, re.M)
        assert description and len(description[1]) <= 1024, skill
        if name != "vault-openchamber":
            body = skill.read_text(encoding="utf-8").split("---", 2)[2]
            assert "`vault-openchamber`" in body, skill
            assert "`openchamber_render`" not in body, skill

    link_count = check_links(document for skill in skills.values() for document in skill.parent.rglob("*.md"))
    print(f"{len(skills)} skills; {link_count} local references resolved")


def check_links(documents):
    link_count = 0
    for document in documents:
        text = document.read_text(encoding="utf-8")
        for target in re.findall(r"(?<!!)\[[^\]\n]+\]\(([^)\n]+)\)", text):
            if "://" in target:
                continue
            path, _, heading = target.partition("#")
            destination = document.parent / path if path else document
            assert destination.exists(), (document, target)
            if heading:
                headings = re.findall(r"^#+ (.+)$", destination.read_text(encoding="utf-8"), re.M)
                anchors = {
                    re.sub(r"[^\w -]", "", title.lower()).replace(" ", "-")
                    for title in headings
                }
                assert heading in anchors, (document, target)
            link_count += 1
    return link_count


def check_templates():
    templates = PACKAGE / "templates"
    documents = [templates / "AGENTS.md", templates / "knowledge-model.md", PACKAGE / "README.md"]
    link_count = check_links(documents)
    print(f"2 optional templates; {link_count} local references across templates and adoption docs resolved")


def check_corpus():
    cases = json.loads(Path(__file__).with_name("cases.json").read_text(encoding="utf-8"))
    routing, behavior = cases["routing"], cases["behavior"]
    assert len({case["id"] for case in routing + behavior}) == len(routing) + len(behavior)
    assert all(case["prompt"].strip() for case in routing + behavior)
    for language in ("de", "en"):
        language_cases = [case for case in routing if case["lang"] == language]
        assert {case["kind"] for case in language_cases} == {"positive", "negative", "ambiguous"}
        positive = {route for case in language_cases if case["kind"] == "positive" for route in case["routes"]}
        assert positive == NAMES - {"vault-openchamber"}, language
        assert any(case["lang"] == language for case in behavior)
    for case in routing:
        assert case["routes"] and set(case["routes"]) <= NAMES - {"vault-openchamber"} | {"none", "clarify"}, case
        if case["kind"] == "ambiguous":
            assert case["rubric"], case
    for case in behavior:
        assert case["pass"], case
        for target in case["evidence"]:
            assert (FIXTURE / target).is_file(), (case["id"], target)

    documents = [path for path in FIXTURE.rglob("*.md")]
    titles = {path.stem for path in documents}
    assert len(documents) == len(titles)
    for path in documents:
        for target in re.findall(r"\[\[([^]]+)\]\]", path.read_text(encoding="utf-8")):
            assert target in titles, (path, target)
    source = (FIXTURE / "Quellen/Lantern field memo.md").read_text(encoding="utf-8")
    copy = (FIXTURE / "Quellen/Umbenannte Abschrift.md").read_text(encoding="utf-8")
    assert source.split("---", 2)[2] == copy.split("---", 2)[2]
    assert "original_id: lantern-memo-17" in source and "original_id: lantern-memo-17" in copy
    assert "CEDAR-FROST-17" in source
    assert not (FIXTURE / "System/notizen-check.mjs").exists()
    print(f"{len(documents)} fixture documents; {len(routing)} routing and {len(behavior)} behavior cases")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--skills-root", type=Path, default=PACKAGE / ".apm" / "skills")
    args = parser.parse_args()
    check_skills(args.skills_root)
    check_templates()
    check_corpus()


if __name__ == "__main__":
    main()
