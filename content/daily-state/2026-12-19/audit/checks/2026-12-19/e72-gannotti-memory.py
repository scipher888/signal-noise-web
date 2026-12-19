import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e72-gannotti-memory', 'artifact': 'episode', 'type': 'attribution', 'story': 'Muse Glimmer 1.5', 'quote': 'Using four-bit cache quantization, Mike Gannotti writes that weights plus a one-million-token context fit in roughly twenty-two point one gibibytes'}


def check(ctx):
    return ctx.require('michaelgannotti', r'Using 4-bit KV-cache quantization, Meta.s INT4 checkpoint fits weights plus a full one-million-token context window in roughly 22\.1 GiB')


if __name__ == '__main__':
    run_cli(CLAIM, check)
