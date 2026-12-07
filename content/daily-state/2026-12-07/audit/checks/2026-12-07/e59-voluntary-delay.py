import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e59-voluntary-delay', 'artifact': 'episode', 'type': 'attribution', 'story': 'Frontier AI regulation', 'quote': 'Voluntarily, Anthropic delayed its next pretraining run by at least six weeks'}


def check(ctx):
    return ctx.require('anthropic', r'We therefore delayed the pretraining of our next model by at least six weeks', r'we undertook it proactively')


if __name__ == '__main__':
    run_cli(CLAIM, check)
