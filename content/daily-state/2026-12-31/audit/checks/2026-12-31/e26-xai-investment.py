import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e26-xai-investment', 'artifact': 'episode', 'type': 'number', 'story': 'Grok distillation', 'quote': 'putting two billion dollars into xAI'}


def check(ctx):
    return ctx.require('spacex', r'It invested \$2 billion in xAI, the company behind Grok, in January')


if __name__ == '__main__':
    run_cli(CLAIM, check)
