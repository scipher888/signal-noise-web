import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e41-bench-cost', 'artifact': 'episode', 'type': 'comparison', 'story': 'Bottega benchmarks', 'quote': "costing thirteen dollars and eighty cents against pi's three dollars and forty cents"}


def check(ctx):
    return ctx.require('bottega', r'bottega solved 46, Claude Code 53 and pi 60, at \$13\.8 against \$9\.7\s+and \$3\.4\b')


if __name__ == '__main__':
    run_cli(CLAIM, check)
