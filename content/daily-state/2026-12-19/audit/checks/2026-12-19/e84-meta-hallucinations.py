import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e84-meta-hallucinations', 'artifact': 'episode', 'type': 'comparison', 'story': 'Muse Glimmer 1.5', 'quote': 'cut hallucinations from eighty-four to thirty-four percent'}


def check(ctx):
    return ctx.require('artificialanlys2', r'cuts its hallucination rate from 84% to 34%')


if __name__ == '__main__':
    run_cli(CLAIM, check)
