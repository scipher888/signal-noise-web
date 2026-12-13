import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e57-artem-filings', 'artifact': 'episode', 'type': 'attribution', 'story': 'TRACE Act', 'quote': 'Public filings compiled by independent writer Artem'}


def check(ctx):
    return ctx.require('framing', r'Artem \(Substack\).*Author-reported investigative analysis citing FEC campaign filings')


if __name__ == '__main__':
    run_cli(CLAIM, check)
