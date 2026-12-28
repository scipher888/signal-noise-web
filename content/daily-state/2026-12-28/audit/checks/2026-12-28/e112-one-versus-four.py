import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e112-one-versus-four', 'artifact': 'episode', 'type': 'comparison', 'story': 'Riemann eight K and Qwen', 'quote': 'beating its original four-try score on its first attempt'}


def check(ctx):
    return ctx.require('riemann', r'Qwen3\.8-27B solves more problems in one attempt than the original model does in four on each of four public benchmarks', note='A pass@1 benchmark comparison, not a claim about any particular sampled attempt.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
