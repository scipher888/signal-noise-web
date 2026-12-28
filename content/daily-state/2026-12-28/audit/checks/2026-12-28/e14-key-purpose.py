import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e14-key-purpose', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Claude Desktop device check', 'quote': 'to unlock a sixty-one-thousand-seven-hundred-twelve-byte WebAssembly scanner'}


def check(ctx):
    return ctx.require('claude2', r'decrypts into a 61,712-byte WebAssembly module using a server-issued grant', r'module capable of running 153 native Windows system queries')


if __name__ == '__main__':
    run_cli(CLAIM, check)
