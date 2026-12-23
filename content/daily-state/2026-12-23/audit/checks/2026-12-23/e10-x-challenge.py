import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e10-x-challenge', 'artifact': 'episode', 'type': 'attribution', 'story': 'Mistral Discovery', 'quote': 'On X, Mistral challenged rival frontier labs'}


def check(ctx):
    return ctx.require('mistralai', r'@MistralAI: A handful of AI companies decide which scientists get frontier AI', r'We believe this is highly unscientific and dangerous')


if __name__ == '__main__':
    run_cli(CLAIM, check)
