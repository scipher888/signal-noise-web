import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e117-device-telemetry', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Umber Finch', 'quote': 'quiet device telemetry'}


def check(ctx):
    return ctx.require('anthropic2', r'hidden device check', r'it could then collect details about your computer', note='Supports a hidden check that could collect device details, not universal collection.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
