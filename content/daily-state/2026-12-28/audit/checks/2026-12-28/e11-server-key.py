import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e11-server-key', 'artifact': 'episode', 'type': 'attribution', 'story': 'Claude Desktop device check', 'quote': "pulled a thirty-two-byte key from Anthropic's servers"}


def check(ctx):
    return ctx.require('claude2', r'The server replied with.*670-byte grant', r'the first 32 bytes of that server grant act as an AES-256-GCM decryption key', note='The key was part of the grant, not a standalone response.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
