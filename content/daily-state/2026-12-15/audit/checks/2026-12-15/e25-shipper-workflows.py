import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e25-shipper-workflows', 'artifact': 'episode', 'type': 'attribution', 'story': 'Skydive', 'quote': 'Dan Shipper of Every praised Skydive acting across browsers, spreadsheets, email, and games as you speak'}


def check(ctx):
    return ctx.require('danshipper', r'We.ve had early access at @every', r'As you talk its starts using your computer across complex tasks.browsing, spreadsheets, emails.even video games')


if __name__ == '__main__':
    run_cli(CLAIM, check)
