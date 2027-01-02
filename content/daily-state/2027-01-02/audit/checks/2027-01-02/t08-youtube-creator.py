import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't08-youtube-creator', 'artifact': 'takeaways', 'type': 'qualifier', 'story': "PewDiePie's Ajax-9B release", 'quote': 'YouTube creator PewDiePie'}


def check(ctx):
    return ctx.require('starplatinum_', r'a YouTuber is building his own AI')


if __name__ == '__main__':
    run_cli(CLAIM, check)
