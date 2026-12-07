import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e25-crutch-and-cage', 'artifact': 'episode', 'type': 'opinion', 'story': 'Freehand', 'quote': 'Heavy scaffolding helps weaker models walk, then turns into a cage once models can steer inside a secure sandbox.'}


def check(ctx):
    return ctx.need('freehand', ctx.find('freehand', r'What served weaker models as a crutch becomes, for frontier models, a cage'), 'Interpretive metaphor; sandboxing was not established as the cause of the reversal.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
