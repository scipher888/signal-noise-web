import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e93-recursive-grading', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Multi-agent drift', 'quote': 'threatens recursive model grading'}


def check(ctx):
    q = ctx.find('multi', r'One of the concerns I have.*recursive self-improvement.*grading the answers of the next generation')
    return ctx.fail('multi', q, 'The source raises a possible risk, not an established effect on recursive grading.') if q else ctx.need('multi', None, 'Check whether the source frames this as a hypothesis.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
