import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e82-saturday-edition', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Daily State of AI', 'quote': 'the Daily State of AI for Saturday'}


def check(ctx):
    return ctx.need(None, None, 'The supplied source texts do not identify the edition or its weekday.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
