import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e99-lambert-view', 'artifact': 'episode', 'type': 'attribution', 'story': 'Grok five', 'quote': "Nathan Lambert's view that the benchmarks look weird and lag Neon by forty-five days and likely further in real use"}


def check(ctx):
    return ctx.require('natolambert', r'@natolambert:.*benchmarks are a bit weird', r'45 days behind neon on AA and I bet much further behind in real world usage')


if __name__ == '__main__':
    run_cli(CLAIM, check)
