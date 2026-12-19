import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't11-cost-ratio', 'artifact': 'takeaways', 'type': 'comparison', 'story': 'Gemini Helium launch', 'quote': "roughly 32 percent of Opus's task cost"}


def check(ctx):
    return ctx.require('artificialanlys', r'Helium \(xhigh\).*Claude Opus 5\.5 \(max, 55\), at ~32% of Opus.s Cost per Task')


if __name__ == '__main__':
    run_cli(CLAIM, check)
