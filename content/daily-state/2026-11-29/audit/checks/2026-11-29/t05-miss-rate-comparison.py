import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't05-miss-rate-comparison', 'artifact': 'takeaways', 'type': 'comparison', 'story': 'Monitor study', 'quote': 'miss rates jumped from 0.2 percent under basic prompts to nearly 23 percent under proxy-tuned attacks'}


def check(ctx):
    return ctx.require('uk2', r'only developed our attacks using feedback from a separate monitor model', r'missed 0\.2% of successful attacks from a basic prompting method, and 23% with a transcript editing attack', note='Comparison uses the approximate endpoint for transcript editing, not an exact 22.7% result.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
