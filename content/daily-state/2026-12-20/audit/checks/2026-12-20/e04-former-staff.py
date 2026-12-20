import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e04-former-staff', 'artifact': 'episode', 'type': 'attribution', 'story': 'Safety departures', 'quote': 'newly detailed sworn declarations from former OpenAI and Anthropic safety staff'}


def check(ctx):
    return ctx.require('safety', r'filings, former employees of OpenAI and Anthropic detailed', r'plaintiffs included sworn declarations', r'former safety researcher at OpenAI', r'Sharma, a machine learning researcher who resigned from Anthropic')


if __name__ == '__main__':
    run_cli(CLAIM, check)
