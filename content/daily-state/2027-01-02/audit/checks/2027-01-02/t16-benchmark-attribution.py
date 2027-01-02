import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't16-benchmark-attribution', 'artifact': 'takeaways', 'type': 'qualifier', 'story': "PewDiePie's Ajax-9B release", 'quote': "in his team's self-reported benchmarks"}


def check(ctx):
    return ctx.require('framing', r'Author-reported model card and self-reported benchmarks; not independently replicated')


if __name__ == '__main__':
    run_cli(CLAIM, check)
