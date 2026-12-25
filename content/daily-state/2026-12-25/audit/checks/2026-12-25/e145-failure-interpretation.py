import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e145-failure-interpretation', 'artifact': 'episode', 'type': 'opinion', 'story': 'DeepMind medical preprint', 'quote': 'twenty-three percent strict completion on multi-file administrative operations and missed drug interactions show where current systems still crack'}


def check(ctx):
    return ctx.need('gemini4', ctx.find('gemini4', r'strict pass@1 topped out at 23\.3% on Neon'), 'Generalizing these examples to current systems is editorial interpretation.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
