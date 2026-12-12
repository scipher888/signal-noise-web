import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e35-clock-versus-effort', 'artifact': 'episode', 'type': 'comparison', 'story': 'Persistent mode', 'quote': 'Instead of choosing a fixed effort level, developers can give Astra a clock tool and up to twenty-four hours to test and refine its own work'}


def check(ctx):
    return ctx.require('openai2', r'Include the hosted clock tool and leave reasoning effort unset', r'Astra can work for up to 24 hours', r'use what it learns from each attempt to improve the next')


if __name__ == '__main__':
    run_cli(CLAIM, check)
