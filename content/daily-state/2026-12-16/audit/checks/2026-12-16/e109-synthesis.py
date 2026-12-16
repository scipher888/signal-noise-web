import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e109-synthesis', 'artifact': 'episode', 'type': 'opinion', 'story': 'Commentary', 'quote': 'inspecting a single prompt, a static exploit, a raw output count, or a clean final answer no longer tells you what an AI system is doing in motion'}


def check(ctx):
    return ctx.need(None, None, 'Cross-story editorial synthesis.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
