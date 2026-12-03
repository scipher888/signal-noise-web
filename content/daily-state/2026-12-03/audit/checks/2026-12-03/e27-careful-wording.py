import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e27-careful-wording', 'artifact': 'episode', 'type': 'opinion', 'story': 'Federal statement', 'quote': 'The federal statement chose careful wording.'}


def check(ctx):
    return ctx.need('pqc', ctx.find('pqc', r'Our current assessment.*immediate and widespread threat'), 'Carefulness is an editorial judgment.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
