import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e12-key-size', 'artifact': 'episode', 'type': 'number', 'story': 'Claude Desktop device check', 'quote': 'thirty-two-byte key'}


def check(ctx):
    return ctx.require('claude2', r'the first 32 bytes of that server grant act as an AES-256-GCM decryption key')


if __name__ == '__main__':
    run_cli(CLAIM, check)
