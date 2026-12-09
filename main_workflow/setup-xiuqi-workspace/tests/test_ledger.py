import os
from pathlib import Path
import subprocess
import tempfile
import unittest


RUNNER = Path(__file__).resolve().parents[1] / "templates/bin/run-chain.sh"


class LedgerFailureTest(unittest.TestCase):
    def run_chain(self, root, ledger, first_script):
        (root / "first.sh").write_text(first_script)
        (root / "second.sh").write_text("touch second-started\n")
        chain = root / "chain.tsv"
        chain.write_text(
            f"first\tscope\t{root}\tfirst.sh\t-\n"
            f"second\tscope\t{root}\tsecond.sh\tfirst\n"
        )
        return subprocess.run(
            ["bash", RUNNER, chain],
            env={**os.environ, "XP_RUN_LEDGER": str(ledger)},
            capture_output=True, text=True, timeout=15,
        )

    def test_unopenable_ledger_blocks_launch(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            result = self.run_chain(root, root, "touch first-started\n")
            self.assertNotEqual(result.returncode, 0)
            self.assertIn(f"{root.name}/first event submit", result.stderr)
            self.assertFalse((root / "first-started").exists())
            self.assertFalse((root / "second-started").exists())

    def test_lost_ledger_blocks_dependent_after_producer_succeeds(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            result = self.run_chain(root, root / "ledger", (
                "until grep -q $'\\tstart\\t' ledger; do sleep 0.02; done\n"
                "mv ledger original-ledger && mkdir ledger\n"
            ))
            self.assertNotEqual(result.returncode, 0)
            self.assertIn(f"{root.name}/first event end", result.stderr)
            self.assertIn(f"{root.name}/second event cancel", result.stderr)
            self.assertFalse((root / "second-started").exists())
