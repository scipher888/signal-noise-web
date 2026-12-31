import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e114-court-outcome-qualifier', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Claude telemetry', 'quote': 'regardless of how the court rules'}


def check(ctx):
    return ctx.need('anthropic', ctx.find('anthropic', r'no findings have been made'), 'This qualifies a moral opinion; it does not assert a court outcome.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
