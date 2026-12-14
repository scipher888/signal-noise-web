import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e06-hands-on-limits', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Astra usage limits', 'quote': "new hands-on tests of GPT-6.3 Astra's tripled usage limits"}


def check(ctx):
    return ctx.require('semianalysis_', r'GPT-6\.3 Astra comes with 3x the usage of earlier Astra models', r'We measured it, and it.s 3x')


if __name__ == '__main__':
    run_cli(CLAIM, check)
