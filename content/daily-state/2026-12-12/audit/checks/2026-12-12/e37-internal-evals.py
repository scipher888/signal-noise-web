import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e37-internal-evals', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Persistent mode', 'quote': "In OpenAI's internal tests"}


def check(ctx):
    return ctx.require('gpt', r'We see the benefits of that extra time on two of our hardest internal evaluations')


if __name__ == '__main__':
    run_cli(CLAIM, check)
