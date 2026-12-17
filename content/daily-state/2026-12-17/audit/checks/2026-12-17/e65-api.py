import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e65-api', 'artifact': 'episode', 'type': 'qualifier', 'story': 'TRACE Act', 'quote': 'even via command line or API'}


def check(ctx):
    return ctx.need('ns123abc', ctx.find('ns123abc', r'required even over CLI and API'), 'Verify interface coverage against the bill; the supplied sentence is an X summary.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
