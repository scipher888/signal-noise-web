import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e38-fbi-report-chain', 'artifact': 'episode', 'type': 'attribution', 'story': 'Gemini breach', 'quote': 'The Verge reports via the Financial Times that the FBI is investigating hackers'}


def check(ctx):
    return ctx.require('gemini', r'The FBI is reportedly investigating the cyberattack against Google', r'the Financial Times reports that Google is working with the agency to resolve the incident')


if __name__ == '__main__':
    run_cli(CLAIM, check)
