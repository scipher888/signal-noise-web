import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e56-trace-limitations', 'artifact': 'episode', 'type': 'attribution', 'story': 'Research telemetry', 'quote': 'Anthropic also cautions its trace ratings omit private channels and lack human validation'}


def check(ctx):
    return ctx.require('anthropic222', r'we miss work done in private channels, direct messages', r'We haven.t validated this dataset.s labels against human raters')


if __name__ == '__main__':
    run_cli(CLAIM, check)
