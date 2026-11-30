import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e65-targets', 'artifact': 'episode', 'type': 'number', 'story': 'Selune', 'quote': 'compiled from one codebase to native, JavaScript, and WebAssembly'}


def check(ctx):
    return ctx.require('iohk_charles', r'compiled from one source to JavaScript, Wasm-GC and native')


if __name__ == '__main__':
    run_cli(CLAIM, check)
