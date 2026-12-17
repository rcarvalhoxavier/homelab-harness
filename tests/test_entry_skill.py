"""The entry skill that skill directories install, and the two skills they must not."""
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ENTRY = ROOT / "skills" / "homelab-harness" / "SKILL.md"
CLONE = "git clone https://github.com/rcarvalhoxavier/homelab-harness.git"


def split(path: Path) -> tuple[str, str]:
    """Return the frontmatter and the body of a SKILL.md."""
    _, frontmatter, body = path.read_text().split("---\n", 2)
    return frontmatter, body


class EntrySkillTest(unittest.TestCase):
    def test_the_name_matches_the_folder(self):
        self.assertRegex(split(ENTRY)[0], r"(?m)^name: homelab-harness$")

    def test_the_description_speaks_to_a_homelab_owner(self):
        fm = " ".join(split(ENTRY)[0].split())
        for words in ("homelab", "Proxmox VE", "Raspberry Pi", "NAS"):
            self.assertIn(words, fm)

    def test_nothing_from_the_repository_runs_before_the_clone(self):
        body = split(ENTRY)[1]
        self.assertIn(CLONE, body)
        self.assertNotIn("bin/", body[: body.index(CLONE)])

    def test_inside_an_installation_it_hands_over_first(self):
        before = split(ENTRY)[1].split(CLONE)[0]
        for text in ("git rev-parse --show-toplevel", ".claude/skills/llm-wiki/SKILL.md", "`llm-wiki`", "`infra-change`"):
            self.assertIn(text, before)

    def test_it_checks_the_requirements_before_cloning(self):
        before = split(ENTRY)[1].split(CLONE)[0]
        self.assertIn("git --version", before)
        self.assertIn("python3 --version", before)

    def test_the_setup_follows_path_1_in_order(self):
        body = split(ENTRY)[1]
        steps = [CLONE, "git remote rename origin upstream", "bin/init --hooks",
                 'git commit -m "wiki: initial schema"', "npx skills remove"]
        positions = [body.index(s) for s in steps]
        self.assertEqual(positions, sorted(positions))

    def test_it_refuses_a_target_that_is_not_empty(self):
        self.assertIn("is not empty", split(ENTRY)[1])

    def test_the_push_happens_only_with_an_origin(self):
        body = split(ENTRY)[1]
        self.assertIn("private", body)
        self.assertIn("only if `origin` exists", body)

    def test_every_command_waits_for_the_reader(self):
        self.assertIn("confirm", split(ENTRY)[1].lower())

    def test_it_touches_no_host_and_needs_no_particular_agent(self):
        body = split(ENTRY)[1]
        self.assertNotRegex(body, r"\b(ssh|pct|qm|pvesh) ")
        self.assertNotIn("Claude Code", body)

    def test_init_runs_with_the_readers_answers(self):
        body = split(ENTRY)[1]
        self.assertIn("bin/init --hooks --mode <mode> --exposure <exposure> --language <language>", body)

    def test_an_old_bash_only_warns_about_the_toolkit(self):
        before = " ".join(split(ENTRY)[1].split(CLONE)[0].split())
        self.assertIn("bash --version", before)
        toolkit = before[before.index("Bash 4.4"):].split(". ")[0]
        self.assertIn("warn", toolkit)
        self.assertNotIn("stop", toolkit)

    def test_outside_a_repository_it_goes_on_to_the_setup(self):
        before = " ".join(split(ENTRY)[1].split(CLONE)[0].split())
        self.assertIn("If it fails, or the root lacks either file, continue to step 2", before)


class DependentSkillsTest(unittest.TestCase):
    def test_the_repository_bound_skills_are_internal(self):
        for name in ("llm-wiki", "infra-change"):
            with self.subTest(name):
                fm = split(ROOT / ".claude/skills" / name / "SKILL.md")[0]
                self.assertRegex(fm, r'(?m)^metadata:\n  internal: "true"$')


if __name__ == "__main__":
    unittest.main()
