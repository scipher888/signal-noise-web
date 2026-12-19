import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't09-opus-tie', 'artifact': 'takeaways', 'type': 'comparison', 'story': 'Gemini Helium launch', 'quote': 'tie Claude Opus 5.5 at 55 on Artificial Analysis Intelligence Index 5.1'}


def check(ctx):
    return ctx.require('artificialanlys', r'Helium \(xhigh\) scores 55 on Artificial Analysis Intelligence Index v5\.1.*level with Claude Opus 5\.5 \(max, 55\)')


if __name__ == '__main__':
    run_cli(CLAIM, check)
