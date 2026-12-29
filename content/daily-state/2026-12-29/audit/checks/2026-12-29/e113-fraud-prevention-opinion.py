import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e113-fraud-prevention-opinion', 'artifact': 'episode', 'type': 'opinion', 'story': 'Umber Finch', 'quote': 'Fighting fake-account resellers is reasonable'}


def check(ctx):
    return ctx.need('anthropic', ctx.find('anthropic', r'create fake accounts in bulk and resell them'), 'Reasonableness is a judgment.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
