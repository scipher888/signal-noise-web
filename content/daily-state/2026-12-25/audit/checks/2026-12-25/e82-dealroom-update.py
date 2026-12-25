import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e82-dealroom-update', 'artifact': 'episode', 'type': 'attribution', 'story': 'OpenAI capability index', 'quote': "Dealroom News reported early Friday on OpenAI's December twenty-third update to its Jagged Frontier report, adding seven unnamed internal models to its OpenAI Capabilities Index"}


def check(ctx):
    return ctx.require('openai2', r'Dec 25, 2026, 05:27 UTC', r'OpenAI on December 23 updated its "Research acceleration: The jagged frontier" report, adding seven previously unpublished internal models to OECI', r'The seven added models were not named or described')


if __name__ == '__main__':
    run_cli(CLAIM, check)
