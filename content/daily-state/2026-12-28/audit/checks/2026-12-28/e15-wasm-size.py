import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e15-wasm-size', 'artifact': 'episode', 'type': 'number', 'story': 'Claude Desktop device check', 'quote': 'sixty-one-thousand-seven-hundred-twelve-byte WebAssembly scanner'}


def check(ctx):
    return ctx.require('claude2', r'Decrypting that block yielded.*a 61,712-byte WebAssembly program')


if __name__ == '__main__':
    run_cli(CLAIM, check)
