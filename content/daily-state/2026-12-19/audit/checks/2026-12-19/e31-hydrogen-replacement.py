import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e31-hydrogen-replacement', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Gemini Helium', 'quote': 'replacing month-old Gemini 4 Hydrogen'}


def check(ctx):
    return ctx.require('gemini2', r'will eventually replace Gemini 4 Hydrogen \(launched just a month ago\)', note='Replacement is a rollout, not immediate removal from every surface.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
