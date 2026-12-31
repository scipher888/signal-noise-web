import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e19-electrek-compute-payment', 'artifact': 'episode', 'type': 'attribution', 'story': 'Grok distillation', 'quote': 'Electrek notes Anthropic expects to pay SpaceX three billion dollars monthly for compute'}


def check(ctx):
    return ctx.require('spacex', r'SpaceX has its own reasons to stay on good terms with Anthropic', r'The AI company expects to pay it \$3 billion a month to rent computing power, according to the Times')


if __name__ == '__main__':
    run_cli(CLAIM, check)
