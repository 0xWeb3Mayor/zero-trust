import json
import subprocess
import sys
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


class SkillPackageTest(unittest.TestCase):
    def test_skill_frontmatter_has_required_fields(self):
        skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        self.assertTrue(skill.startswith("---\n"))
        frontmatter = skill.split("---", 2)[1]
        self.assertIn("name: zero-trust-ai-agents", frontmatter)
        self.assertIn("description:", frontmatter)
        self.assertNotIn("[TODO", skill)

    def test_openai_yaml_default_prompt_mentions_skill(self):
        config = (ROOT / "agents" / "openai.yaml").read_text(encoding="utf-8")
        self.assertIn("display_name:", config)
        self.assertIn("$zero-trust-ai-agents", config)

    def test_example_inventory_is_valid_json(self):
        path = ROOT / "examples" / "agent-inventory.example.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        self.assertIn("controls", data)
        self.assertIn("identity", data["controls"])

    def test_assessment_script_runs(self):
        script = ROOT / "scripts" / "zt_agent_assessment.py"
        example = ROOT / "examples" / "agent-inventory.example.json"
        result = subprocess.run(
            [sys.executable, str(script), str(example)],
            check=True,
            capture_output=True,
            text=True,
        )
        self.assertIn("Zero Trust AI Agent Assessment", result.stdout)
        self.assertIn("Control Matrix", result.stdout)


if __name__ == "__main__":
    unittest.main()
