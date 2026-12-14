import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't03-no-model-qualifier', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'Anthropic risk update', 'quote': 'his company holds no model too dangerous or unpredictable to release'}


def check(ctx):
    return ctx.require('superalesha', r'Asked directly on camera if Anthropic has any models right now too dangerous or unpredictable to release, Dario .* says "No"', note='Supports what was said, not independent verification of the claim.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
