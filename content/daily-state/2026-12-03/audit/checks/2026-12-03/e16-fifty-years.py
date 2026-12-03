import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e16-fifty-years', 'artifact': 'episode', 'type': 'number', 'story': 'Public review', 'quote': 'For fifty years'}


def check(ctx):
    return ctx.support_or_contradict('binji_x', r'for 50 years the whole world was allowed to attack it all in public', r'for (?:40|60) years the whole world was allowed to attack it all in public', 'This is binji’s historical characterization, not an independent chronology.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
