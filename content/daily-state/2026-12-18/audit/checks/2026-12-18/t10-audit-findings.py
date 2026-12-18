import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't10-audit-findings', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'AI benchmark audit', 'quote': 'documented unstated grader rules, leaked answer keys, and hidden timeouts across major AI benchmarks'}


def check(ctx):
    return ctx.require('gpt63', r'Graders failed right answers over unstated rules', r'The agent downloads the answer key from GitHub OSWorld', r'ended with harness_exit, yet the published metadata records timedOut: false', r'They cover coding \(DeepSWE and NVIDIA Open-SWE-Traces\), computer use \(OSWorld\), retrieval \(RTEB\), and long-horizon knowledge work \(GDPx\)')


if __name__ == '__main__':
    run_cli(CLAIM, check)
