import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e37-x-confusion', 'artifact': 'episode', 'type': 'opinion', 'story': 'Reaction on X', 'quote': 'On X, that gap between urgent warning and missing evidence sparked instant confusion before settling into a sharper debate.'}


def check(ctx):
    return ctx.need('binji_x', ctx.find('binji_x', r'half the timeline says'), 'Timing, causation and debate quality are not established by the anecdotal account.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
