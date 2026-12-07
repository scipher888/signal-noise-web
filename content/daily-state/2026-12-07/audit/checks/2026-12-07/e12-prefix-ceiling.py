import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e12-prefix-ceiling', 'artifact': 'episode', 'type': 'number', 'story': 'Freehand', 'quote': 'up to fifteen thousand tokens'}


def check(ctx):
    return ctx.support_or_contradict('freehand', r'Codex exposes 23 callable entry points.*15(?:,000|\.0K)-token static prefix', r'Codex exposes 23 callable entry points.*15\.1K-token static prefix', 'About 15,000 is a rounding; up to 15,000 reads as a ceiling.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
