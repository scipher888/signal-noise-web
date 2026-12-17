import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e105-software-opinion', 'artifact': 'episode', 'type': 'opinion', 'story': 'TRACE Act', 'quote': 'Forcing platforms to collect names, phone numbers, and government ID to download model weights over a command line or API misunderstands how software moves'}


def check(ctx):
    return ctx.need('ns123abc', ctx.find('ns123abc', r'plus government ID to upload'), 'The conclusion is opinion; the factual premise conflates upload and download requirements in the cited summary.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
