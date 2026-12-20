import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e102-cancellation-impact', 'artifact': 'episode', 'type': 'comparison', 'story': 'Claude boycott', 'quote': 'Canceling subscriptions hits harder and cleaner than breaking open licensing'}


def check(ctx):
    return ctx.need('mitnc2', ctx.find('mitnc2', r'we can.t independently verify identity, billing or cancellation'), 'No comparable impact measures; “cleaner” is a value judgment.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
