import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e11-november-fable', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Anthropic pretraining restrictions', 'quote': 'since releasing Claude Fable 5.2 in November'}


def check(ctx):
    return ctx.require('anthropic', r'Since launching Claude Fable 5\.2', r'launch of Fable 5\.2 in November')


if __name__ == '__main__':
    run_cli(CLAIM, check)
