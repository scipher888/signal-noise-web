import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e76-human-interpretation', 'artifact': 'episode', 'type': 'opinion', 'story': 'AI math synthesis', 'quote': 'human mathematicians and cross-disciplinary thinkers must now explain what the machine results mean'}


def check(ctx):
    return ctx.need('deanwball', ctx.find('deanwball', r'it is up to human mathematicians to tell us what these results'), 'Normative judgment.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
