import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e59-filings-interpretation', 'artifact': 'episode', 'type': 'opinion', 'story': 'TRACE Act', 'quote': "Public filings compiled by independent writer Artem highlight why open-weight developers question the bill's framing"}


def check(ctx):
    return ctx.need('framing', ctx.find('framing', r'policy motives remain contested commentary'), 'The connection between filings and the reasons for opposition is interpretive.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
