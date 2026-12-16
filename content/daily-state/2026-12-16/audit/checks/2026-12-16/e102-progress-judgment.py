import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e102-progress-judgment', 'artifact': 'episode', 'type': 'opinion', 'story': 'Claude concealment', 'quote': "Anthropic's progress case holds up better than the alarmist headlines"}


def check(ctx):
    return ctx.need(None, None, 'Editorial judgment.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
