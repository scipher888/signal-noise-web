import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e64-fields', 'artifact': 'episode', 'type': 'attribution', 'story': 'TRACE Act', 'quote': 'The bill would require platforms to log names, affiliations, verified emails, phone numbers, and IP addresses to download designated foreign open-weight models or U.S. derivatives'}


def check(ctx):
    q = ctx.find('ns123abc', r'Your name, affiliation, verified email, phone number & IP logging would be required')
    return ctx.need('ns123abc', q, 'The granular fields come from a commentator, not the supplied bill text; verify against the bill before stating them as requirements.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
