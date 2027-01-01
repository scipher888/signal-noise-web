import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e88-astra-cost-comparison', 'artifact': 'episode', 'type': 'comparison', 'story': 'Grok five', 'quote': 'ahead of GPT six point three Astra at under half the per-task cost'}


def check(ctx):
    return ctx.require('semianalysis_', r'It scores slightly above GPT-6\.3 Astra \(29\.3%\) at less than half the cost: \$51\.28 per task on average at list price, vs\. \$117\.89')


if __name__ == '__main__':
    run_cli(CLAIM, check)
