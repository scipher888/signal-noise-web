import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e72-graylin-monopoly', 'artifact': 'episode', 'type': 'attribution', 'story': 'AI geopolitics', 'quote': 'Alvin Wang Graylin told Clash Report that open models and falling costs prevent any lasting national monopoly'}


def check(ctx):
    return ctx.require('us', r'Alvin Wang Graylin told Clash Report that no country can win an AI race.*monopolized', r'He argued that open-source models, already widely used, make lasting national monopolies over the technology unrealistic', r'He said the cost of a given level of intelligence is falling about')


if __name__ == '__main__':
    run_cli(CLAIM, check)
