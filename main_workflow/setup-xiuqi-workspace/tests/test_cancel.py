import os
from pathlib import Path
import subprocess
import tempfile
import time
import unittest


RUNNER = Path(__file__).resolve().parents[1] / "templates/bin/run-chain.sh"


class CancellationTest(unittest.TestCase):
    def test_term_to_runner_stops_job_descendants(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "job.sh").write_text(
                "(trap '' TERM; touch ready; sleep 4; touch unexpected) &\nwait\n"
            )
            (root / "chain.tsv").write_text(
                f"first\tscope\t{root}\tjob.sh\t-\n"
                f"second\tscope\t{root}\tjob.sh\tfirst\n"
            )
            ledger = root / "ledger.tsv"
            with subprocess.Popen(
                ["bash", RUNNER, root / "chain.tsv"],
                env={**os.environ, "XP_RUN_LEDGER": str(ledger)},
            ) as runner:
                try:
                    deadline = time.monotonic() + 5
                    while not (root / "ready").exists():
                        self.assertLess(time.monotonic(), deadline)
                        time.sleep(0.02)
                    runner.terminate()
                    self.assertEqual(runner.wait(timeout=8), 143)
                finally:
                    runner.kill()
            time.sleep(4)
            self.assertFalse((root / "unexpected").exists())
            events = [row.split("\t") for row in ledger.read_text().splitlines()[1:]]
            self.assertEqual([r[3] for r in events if r[1] == "cancel"], ["first", "second"])
            self.assertEqual([r[3] for r in events if r[1] == "start"], ["first"])


if __name__ == "__main__":
    unittest.main()
