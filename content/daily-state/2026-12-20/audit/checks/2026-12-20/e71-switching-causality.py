import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e71-switching-causality', 'artifact': 'episode', 'type': 'comparison', 'story': 'API costs and quotas', 'quote': 'per-task pricing and merged quotas pushed developers toward cheaper options'}


def check(ctx):
    return ctx.need('miem1enssm', ctx.find('miem1enssm', r'Just a Google AI Pro user'), 'Individual accounts do not establish a broader shift to cheaper options or that Google AI Pro was cheaper.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
