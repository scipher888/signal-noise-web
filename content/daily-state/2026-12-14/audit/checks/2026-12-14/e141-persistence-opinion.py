import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e141-persistence-opinion', 'artifact': 'episode', 'type': 'opinion', 'story': 'Daily briefing', 'quote': 'models have plenty of raw persistence now'}


def check(ctx):
    return ctx.need('gpt63', ctx.find('gpt63', r'It can work independently for hours, sometimes for more than a day'), '“Plenty” is evaluative; this source describes one model mode.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
