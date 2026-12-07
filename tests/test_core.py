import unittest
from src.core import build_blueprint


class TestComboBlueprint(unittest.TestCase):
    def test_combo_passes_gate(self):
        bp = build_blueprint("amz34-agent-agents-llm-mesh", 3, 10.0)
        self.assertTrue(bp.compliant)
        self.assertGreaterEqual(bp.source_count, 2)


if __name__ == "__main__":
    unittest.main()
