import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e99-astra-score-cost', 'artifact': 'episode', 'type': 'number', 'story': 'DeepSeek Flash', 'quote': 'sixty-four point seven for twenty-seven dollars and sixteen cents'}


def check(ctx):
    return ctx.require('pawelhuryn', r'GPT-6\.3 Astra \(max\): 64\.7 for \$27\.16\b')


if __name__ == '__main__':
    run_cli(CLAIM, check)
