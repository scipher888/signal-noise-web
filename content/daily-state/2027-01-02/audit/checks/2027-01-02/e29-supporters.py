import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e29-supporters', 'artifact': 'episode', 'type': 'attribution', 'story': 'Ajax and Odysseus', 'quote': 'Supporters cheer transparent credits and local consumer power'}


def check(ctx):
    return ctx.need('starplatinum_', ctx.find('starplatinum_', r'a YouTuber is building his own AI using technology released by two Chinese companies'), 'Check whether the reactions explicitly praise both attribution and local capability.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
