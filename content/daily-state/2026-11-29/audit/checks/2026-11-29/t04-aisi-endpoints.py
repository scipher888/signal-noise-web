import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't04-aisi-endpoints', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'Monitor study', 'quote': 'the UK AI Security Institute found miss rates jumped from 0.2 percent under basic prompts to nearly 23 percent under proxy-tuned attacks'}


def check(ctx):
    return ctx.require('uk2', r'AISI.s Red Team tested', r'only developed our attacks using feedback from a separate monitor model', r'monitor missed 0\.2% of successful attacks from a basic prompting method, and 23% with a transcript editing attack', note='The high endpoint refers specifically to transcript editing within the proxy-feedback study, not proxy prompt tuning alone; 23% is rounded.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
