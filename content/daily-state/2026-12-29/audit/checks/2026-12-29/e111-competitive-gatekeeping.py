import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e111-competitive-gatekeeping', 'artifact': 'episode', 'type': 'opinion', 'story': 'Foldseek and Claude', 'quote': 'every safety refusal starts looking like competitive gatekeeping'}


def check(ctx):
    return ctx.need('steinegger', ctx.find('steinegger', r'There is no sign that he was singled out'), 'Editorial impression, not evidence of a competitive motive.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
