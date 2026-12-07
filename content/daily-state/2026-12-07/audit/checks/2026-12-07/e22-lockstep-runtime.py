import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e22-lockstep-runtime', 'artifact': 'episode', 'type': 'comparison', 'story': 'Freehand', 'quote': 'in a locked side-by-side rerun the rival harnesses ran seventeen to sixty-two percent slower'}


def check(ctx):
    q = ctx.find('freehand', r'in a controlled side-by-side rerun, each of the other harnesses takes 17[–-]62% longer')
    if q:
        return ctx.fail('freehand', q, 'The figures are increases in elapsed time, not decreases in speed; they summarize a subset rerun.')
    return ctx.need('freehand', None, 'Verify the rerun metric and denominator.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
