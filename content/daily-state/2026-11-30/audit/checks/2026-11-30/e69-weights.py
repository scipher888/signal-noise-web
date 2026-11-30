import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e69-weights', 'artifact': 'episode', 'type': 'comparison', 'story': 'Qwen Audio', 'quote': 'rather than an open-weight release'}


def check(ctx):
    return ctx.require('alibaba_qwen', r'own managed service; not an independent benchmark or open-weight release')


if __name__ == '__main__':
    run_cli(CLAIM, check)
