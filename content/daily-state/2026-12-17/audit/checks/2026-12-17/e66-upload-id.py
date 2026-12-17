import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e66-upload-id', 'artifact': 'episode', 'type': 'qualifier', 'story': 'TRACE Act', 'quote': 'government ID to upload'}


def check(ctx):
    return ctx.need('ns123abc', ctx.find('ns123abc', r'plus government ID to upload'), 'Verify the upload requirement against the bill.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
