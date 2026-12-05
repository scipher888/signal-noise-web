import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e32-vague-proxies', 'artifact': 'episode', 'type': 'opinion', 'story': 'Compute thresholds', 'quote': 'lowering thresholds without objective safety gates trades one vague proxy for another'}


def check(ctx):
    return ctx.need('krishnanrohit', ctx.find('krishnanrohit', r'none of them seem nearly specific enough about whether they indicate you should release a model or not'), 'Editorial judgment about policy proxies.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
