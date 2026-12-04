import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e46-revealing-demo', 'artifact': 'episode', 'type': 'opinion', 'story': 'Crashtral', 'quote': 'Even more revealing is the workflow demo inside Mistral Vibe.'}


def check(ctx):
    return ctx.need('mistral', ctx.find('mistral', r'An integration with Mistral Vibe shows'), 'Whether the demo is more revealing is editorial.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
