import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e60-umber-patched', 'artifact': 'episode', 'type': 'attribution', 'story': 'Anthropic telemetry and retention', 'quote': 'Anthropic states it patched Umber Finch'}


def check(ctx):
    return ctx.require('anthropic', r'Anthropic says it has now terminated the test, removed its code from the app')


if __name__ == '__main__':
    run_cli(CLAIM, check)
