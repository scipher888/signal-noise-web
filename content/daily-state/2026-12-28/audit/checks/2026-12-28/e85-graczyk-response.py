import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e85-graczyk-response', 'artifact': 'episode', 'type': 'attribution', 'story': 'Graczyk oversight clash', 'quote': 'Graczyk countered that he speaks only for himself and favors heavy democratic regulation'}


def check(ctx):
    return ctx.require('anthropic2', r'Graczyk, for his part, says he speaks for himself', r'he floated a system of .heavy democratic control and regulation')


if __name__ == '__main__':
    run_cli(CLAIM, check)
