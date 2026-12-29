import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e98-kernel-automation', 'artifact': 'episode', 'type': 'attribution', 'story': 'Open versus closed', 'quote': 'described AI automating his kernel craft'}


def check(ctx):
    return ctx.require('snowden2', r'AI gradually took over the peripheral tasks of kernel development', r'very heart of the craft.*the design and implementation of kernels themselves')


if __name__ == '__main__':
    run_cli(CLAIM, check)
