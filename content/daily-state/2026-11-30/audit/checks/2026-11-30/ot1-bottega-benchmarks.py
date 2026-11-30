import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'ot1-bottega-benchmarks', 'artifact': 'takeaways', 'type': 'objection', 'story': 'Bottega', 'quote': None}


def check(ctx):
    s = ctx.find('framing', r'benchmark claims against pi are author-reported')
    p = r'(?:author|creator|project)[- ]reported (?:tests|benchmarks|results|comparisons)|Bottega.s own (?:tests|benchmarks)'
    return ctx.ok('framing', s) if ctx.art_has(p) else ctx.fail('framing', s, 'Label the pi comparisons as project-reported.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
