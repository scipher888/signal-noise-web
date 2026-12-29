import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e106-theft-editorial', 'artifact': 'episode', 'type': 'opinion', 'story': 'Foldseek and Claude', 'quote': 'viral accusations of theft miss the mark'}


def check(ctx):
    return ctx.need('steinegger', ctx.find('steinegger', r'Steinegger doesn.t appear to have alleged a breach'), 'Editorial assessment; no apparent breach allegation is not a finding about theft.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
