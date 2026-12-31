import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e69-health-query', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Claude telemetry', 'quote': 'including a personal query about vitamin B twelve and pins and needles'}


def check(ctx):
    return ctx.require('anthropic2', r'including a personal health query', r'B12%20and%20pins%20and%20needles%20relief')


if __name__ == '__main__':
    run_cli(CLAIM, check)
