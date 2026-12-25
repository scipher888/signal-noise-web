import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e28-neon-score', 'artifact': 'episode', 'type': 'number', 'story': 'DeepMind medical preprint', 'quote': 'sixty-seven point zero five percent'}


def check(ctx):
    return ctx.require('gemini4', r'Gemini 4 Neon \(xhigh\)\s+67\.05\s+69\.67', r'12-bench macro \(%\)')


if __name__ == '__main__':
    run_cli(CLAIM, check)
