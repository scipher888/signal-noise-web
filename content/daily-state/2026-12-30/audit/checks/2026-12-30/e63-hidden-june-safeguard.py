import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e63-hidden-june-safeguard', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Anthropic telemetry and retention', 'quote': 'a June hidden safeguard'}


def check(ctx):
    return ctx.require('anthropic2', r'a decision Anthropic made back in June', r'we launched a safeguard that weakened Claude.s responses without telling users')


if __name__ == '__main__':
    run_cli(CLAIM, check)
