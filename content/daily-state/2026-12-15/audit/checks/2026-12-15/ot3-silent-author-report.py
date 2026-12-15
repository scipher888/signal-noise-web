import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'ot3-silent-author-report', 'artifact': 'takeaways', 'type': 'objection', 'story': 'Silent Earth benchmark', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'Author-reported 21-run sandbox experiment by Octopus OS creator vechen')
    return ctx.ok('framing', q) if ctx.art_has(r'(?:author-reported|vechen.s Silent Earth (?:benchmark|experiment|report)|vechen (?:reports|ran))') else ctx.fail('framing', q, 'Identify the benchmark as reported by its author.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
