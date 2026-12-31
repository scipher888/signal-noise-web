import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e87-potential-flaw-ratio', 'artifact': 'episode', 'type': 'number', 'story': 'Ramp audit', 'quote': 'three times as many potential flaws'}


def check(ctx):
    return ctx.require('ramp', r'DeepSeek identified 3 times as many potential vulnerabilities')


if __name__ == '__main__':
    run_cli(CLAIM, check)
