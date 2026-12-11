import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e43-hidden-reasoning', 'artifact': 'episode', 'type': 'comparison', 'story': 'Model Seven evaluation', 'quote': 'With reasoning hidden, evasion jumped to thirty-six percent'}


def check(ctx):
    return ctx.require('asad0801', r'When the monitor could see .*?no model tested got past it: 0%', r'When the reasoning was hidden .*?Model 7 evaded it 36% of the time')


if __name__ == '__main__':
    run_cli(CLAIM, check)
