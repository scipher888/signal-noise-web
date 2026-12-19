import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e38-helium-index-score', 'artifact': 'episode', 'type': 'number', 'story': 'Gemini Helium', 'quote': 'On Artificial Analysis Intelligence Index five point one, Helium at extra high scores fifty-five'}


def check(ctx):
    return ctx.require('artificialanlys', r'Helium \(xhigh\) scores 55 on Artificial Analysis Intelligence Index v5\.1')


if __name__ == '__main__':
    run_cli(CLAIM, check)
