import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e31-senior-escalations', 'artifact': 'episode', 'type': 'attribution', 'story': 'AI Teammates', 'quote': 'pinged senior leaders over minor snags'}


def check(ctx):
    return ctx.require('mollick', r'a bad habit of reaching out to senior people for minor problems')


if __name__ == '__main__':
    run_cli(CLAIM, check)
