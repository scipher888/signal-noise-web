import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e75-ball-attribution', 'artifact': 'episode', 'type': 'attribution', 'story': 'AI math synthesis', 'quote': 'Commentator Dean W. Ball argued human mathematicians and cross-disciplinary thinkers must now explain what the machine results mean'}


def check(ctx):
    q = ctx.find('deanwball', r'There is something to the idea.*human mathematicians.*I hope, people from other disciplines')
    return ctx.fail('deanwball', q, '“Must” makes a tentative endorsement and a hope sound categorical.') if q else ctx.need('deanwball', None, 'Verify Ball’s wording and qualifiers.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
