import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e87-builders-measurements', 'artifact': 'episode', 'type': 'attribution', 'story': 'Astra usage limits', 'quote': 'builders and analysts shared new measurements of its tripled usage allowance'}


def check(ctx):
    return ctx.require('framing', r'builders and analysts.*(?:measured|measurements).*(?:3x|tripled).*usage', note='The supplied measurements are attributed to SemiAnalysis, not also to builders.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
