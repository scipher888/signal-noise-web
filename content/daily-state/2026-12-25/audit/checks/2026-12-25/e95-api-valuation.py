import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e95-api-valuation', 'artifact': 'episode', 'type': 'qualifier', 'story': 'OpenAI capability index', 'quote': 'median daily API-valued usage cost'}


def check(ctx):
    return ctx.require('openai2', r'Median daily usage valued at API list prices', note='An API list-price valuation, not a measure of actual spending.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
