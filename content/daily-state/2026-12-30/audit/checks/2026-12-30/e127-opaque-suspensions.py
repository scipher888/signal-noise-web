import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e127-opaque-suspensions', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Anthropic telemetry and retention', 'quote': 'opaque account suspensions'}


def check(ctx):
    return ctx.need('anthropic2', ctx.find('anthropic2', r'it was rejected the same day as a .final decision., with no reason given'), 'The example supports a reported unexplained appeal denial; review the scope of the broader characterization.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
