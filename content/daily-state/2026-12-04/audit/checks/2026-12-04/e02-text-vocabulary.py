import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e02-text-vocabulary', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Opening', 'quote': 'Standard text models have no vocabulary for that kind of mechanical failure'}


def check(ctx):
    return ctx.need('mistral', ctx.find('mistral', r'AI has to learn the physics that shapes them'), 'Learning physics is not the same as lacking vocabulary; verify what the claim means.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
