import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e12-frontier-scope', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Federal AI agency', 'quote': 'regulating only the handful of labs building potentially catastrophic systems'}


def check(ctx):
    return ctx.require('sama', r'focus exclusively on the handful of companies developing the most advanced AI systems, and only on systems reasonably capable of causing catastrophic harm')


if __name__ == '__main__':
    run_cli(CLAIM, check)
