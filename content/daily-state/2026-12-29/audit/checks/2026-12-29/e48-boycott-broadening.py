import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e48-boycott-broadening', 'artifact': 'episode', 'type': 'attribution', 'story': 'Developer boycott', 'quote': 'On X, backlash broadened into a boycott.'}


def check(ctx):
    return ctx.require('steinegger', r'Users cancelled subscriptions under the #declaude banner', r'developers wrote an .MIT \+ No Claude. licence', note='Documents observable boycott actions, not the number of participants.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
