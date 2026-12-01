import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't09-team-expense', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'AI in multiplayer firms', 'quote': "at the team's expense"}


def check(ctx):
    return ctx.require('mollick', r'the AI would often give them what they wanted at the expense of the team')


if __name__ == '__main__':
    run_cli(CLAIM, check)
