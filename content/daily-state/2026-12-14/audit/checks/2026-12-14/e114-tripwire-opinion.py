import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e114-tripwire-opinion', 'artifact': 'episode', 'type': 'opinion', 'story': 'Tracebit game traps', 'quote': 'a smart tripwire against mid-tier models today'}


def check(ctx):
    return ctx.need(None, None, 'Evaluative claim with no defined model tier.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
