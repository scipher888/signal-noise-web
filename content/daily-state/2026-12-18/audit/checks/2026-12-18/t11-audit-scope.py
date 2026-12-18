import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't11-audit-scope', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'AI benchmark audit', 'quote': 'across major AI benchmarks'}


def check(ctx):
    return ctx.require('gpt63', r'diverse set of public benchmarks', r'They cover coding \(DeepSWE and NVIDIA Open-SWE-Traces\), computer use \(OSWorld\), retrieval \(RTEB\), and long-horizon knowledge work \(GDPx\)')


if __name__ == '__main__':
    run_cli(CLAIM, check)
