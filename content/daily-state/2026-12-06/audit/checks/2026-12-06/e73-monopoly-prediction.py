import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e73-monopoly-prediction', 'artifact': 'episode', 'type': 'opinion', 'story': 'AI geopolitics', 'quote': 'open models and falling costs prevent any lasting national monopoly'}


def check(ctx):
    return ctx.need('us', ctx.find('us', r'make lasting national monopolies over the technology unrealistic'), 'This is Graylin’s strategic prediction, not a verified outcome.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
