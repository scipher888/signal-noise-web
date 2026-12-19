import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e93-cost-versus-naming', 'artifact': 'episode', 'type': 'opinion', 'story': 'Gemini Helium', 'quote': 'the cost-and-speed shift matters more than dropping version numbers'}


def check(ctx):
    return ctx.need('gemini2', ctx.find('gemini2', r'Gemini is dropping numbering entirely'), 'Relative importance is editorial.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
