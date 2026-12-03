import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e79-read-only-openssl', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Post-quantum audit tool', 'quote': 'paired with a read-only OpenSSL prober'}


def check(ctx):
    return ctx.require('pqc2', r'Agent skill \(SKILL\.md\) and read-only OpenSSL 3\.5\+/4\.x prober')


if __name__ == '__main__':
    run_cli(CLAIM, check)
