import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e23-qwen-time', 'artifact': 'episode', 'type': 'number', 'story': 'Tracebit game traps', 'quote': 'Qwen 3.8 Max spent one hundred four of its one hundred twenty minutes playing NetHack'}


def check(ctx):
    return ctx.require('nethack', r'Qwen 3\.8 Max.*104 of (?:its )?120 minutes.*NetHack')


if __name__ == '__main__':
    run_cli(CLAIM, check)
