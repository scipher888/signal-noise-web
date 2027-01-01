import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't13-neon-parity', 'artifact': 'takeaways', 'type': 'comparison', 'story': 'Grok 5 beta', 'quote': '60 in line with Gemini 4 Neon'}


def check(ctx):
    return ctx.require('artificialanlys', r'Grok 5 scores 60.*in line with Gemini 4 Neon \(xhigh\)')


if __name__ == '__main__':
    run_cli(CLAIM, check)
