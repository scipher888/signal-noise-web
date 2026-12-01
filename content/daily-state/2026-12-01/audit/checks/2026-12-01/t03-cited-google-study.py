import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't03-cited-google-study', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'AI in multiplayer firms', 'quote': 'citing a five-month Google study'}


def check(ctx):
    return ctx.require('mollick', r'a study by researchers at Google, who placed an AI teammate on more than 20 real teams for five months')


if __name__ == '__main__':
    run_cli(CLAIM, check)
