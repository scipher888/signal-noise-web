import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e47-vibe-demo', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Crashtral', 'quote': 'the workflow demo inside Mistral Vibe'}


def check(ctx):
    return ctx.require('mistral', r'An integration with Mistral Vibe shows what agentic engineering could look like')


if __name__ == '__main__':
    run_cli(CLAIM, check)
