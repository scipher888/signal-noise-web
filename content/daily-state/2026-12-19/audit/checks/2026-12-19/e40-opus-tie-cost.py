import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e40-opus-tie-cost', 'artifact': 'episode', 'type': 'comparison', 'story': 'Gemini Helium', 'quote': "tying Claude Opus 5.5 at roughly thirty-two percent of Opus's task cost"}


def check(ctx):
    return ctx.require('artificialanlys', r'Helium \(xhigh\) scores 55.*level with Claude Opus 5\.5 \(max, 55\), at ~32% of Opus.s Cost per Task')


if __name__ == '__main__':
    run_cli(CLAIM, check)
