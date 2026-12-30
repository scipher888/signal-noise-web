import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e80-argued-inconsistency', 'artifact': 'episode', 'type': 'comparison', 'story': 'Claude constitution', 'quote': 'contradicted its February Pentagon refusal on autonomous weapons by consulting a supporter of autonomous targeting'}


def check(ctx):
    return ctx.require('wallyrashid', r'Asking for Navon.s feedback.*at odds with Anthropic.s stance on AI use in warfare', r'In February, Anthropic refused to let the Pentagon use Claude to power its fully autonomous weapons', r'Navon made the case for autonomous weapons that can strike targets without human intervention', note='Supports Rashid’s criticism, not a finding of a formal policy contradiction.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
