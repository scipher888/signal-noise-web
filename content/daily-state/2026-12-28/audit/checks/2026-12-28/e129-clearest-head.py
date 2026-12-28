import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e129-clearest-head', 'artifact': 'episode', 'type': 'opinion', 'story': 'Graczyk oversight clash', 'quote': 'Miles Brundage has the clearest head in the room'}


def check(ctx):
    return ctx.need('miles_brundage', ctx.find('miles_brundage', r'have a public hearing'), 'Editorial ranking.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
