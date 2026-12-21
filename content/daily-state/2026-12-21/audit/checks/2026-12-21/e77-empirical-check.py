import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e77-empirical-check', 'artifact': 'episode', 'type': 'opinion', 'story': 'Weight-space programming', 'quote': 'excitement over gradient-free weight-space programming met an empirical check'}


def check(ctx):
    return ctx.need('weight', ctx.find('weight', r'we evaluate WSP against GRPO under a matched protocol'), 'Editorial synthesis of the benchmark and the public reaction.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
