import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't08-false-or-known', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'Anthropic conjecture catalog', 'quote': 'unconfirmed leads may prove false or already known'}


def check(ctx):
    return ctx.require('claude', r'haven.t been confirmed by experiment', r'Some will undoubtedly prove false; others may already be known to scientists')


if __name__ == '__main__':
    run_cli(CLAIM, check)
