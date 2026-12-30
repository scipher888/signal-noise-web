import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e140-closed-dinner-judgment', 'artifact': 'episode', 'type': 'opinion', 'story': 'Claude constitution', 'quote': 'The real failure is treating moral governance like a closed dinner party instead of an auditable public process'}


def check(ctx):
    return ctx.need(None, None, 'Editorial metaphor and process judgment.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
