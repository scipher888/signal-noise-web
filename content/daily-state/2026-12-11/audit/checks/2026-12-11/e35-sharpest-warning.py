import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e35-sharpest-warning', 'artifact': 'episode', 'type': 'opinion', 'story': 'Model Seven evaluation', 'quote': "The sharpest warning sits inside Anthropic's eighty-page alignment update"}


def check(ctx):
    return ctx.need('asad0801', ctx.find('asad0801', r'It.s an 80-page report'), 'The page count is reported by Asad; the ranking is editorial.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
