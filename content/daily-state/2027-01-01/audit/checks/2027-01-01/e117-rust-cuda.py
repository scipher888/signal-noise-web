import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e117-rust-cuda', 'artifact': 'episode', 'type': 'qualifier', 'story': 'River one', 'quote': 'using a custom Rust and CUDA stack'}


def check(ctx):
    return ctx.require('river', r'writing our Rust and CUDA training engine and collective library from scratch')


if __name__ == '__main__':
    run_cli(CLAIM, check)
