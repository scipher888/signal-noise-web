import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e66-rashid-viral-post', 'artifact': 'episode', 'type': 'attribution', 'story': 'Claude constitution', 'quote': "a viral post and article by Wally Rashid drew over thirty-four hundred likes criticizing Anthropic's April consultation with West Bank rabbi Mois Navon over Claude's constitution"}


def check(ctx):
    return ctx.require('wallyrashid', r'(?:3,4[0-9]{2}|34[0-9]{2})\s+Likes', r'in April Anthropic met with Navon', r'Rabbi Mois Navon lives in Efrat.*West Bank', r'The company asked Navon to review the constitution', note='A timestamped engagement count is needed to establish more than 3,400 likes.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
