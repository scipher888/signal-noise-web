import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e120-two-passes', 'artifact': 'episode', 'type': 'number', 'story': 'Grok claims', 'quote': 'running looped layers twice per token'}


def check(ctx):
    return ctx.require('spacex', r'Looped means the model reuses some of its layers more than once per token', r'because the same layers run twice', note='Twice applies to the layers in the described loop, not all layers or every looped model.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
