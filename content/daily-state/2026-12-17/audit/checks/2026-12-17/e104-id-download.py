import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e104-id-download', 'artifact': 'episode', 'type': 'qualifier', 'story': 'TRACE Act', 'quote': 'Forcing platforms to collect names, phone numbers, and government ID to download model weights over a command line or API'}


def check(ctx):
    q = ctx.find('ns123abc', r'Your name, affiliation, verified email, phone number & IP logging.*even over CLI and API \(plus government ID to upload\)')
    return ctx.fail('ns123abc', q, 'The cited summary attaches government ID to uploads, not downloads.') if q else ctx.need('ns123abc', None, 'Verify separate upload and download requirements.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
