import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e52-showcase-lesson', 'artifact': 'episode', 'type': 'opinion', 'story': 'Tennis showcase', 'quote': "OpenAI's showcase tennis video showed the gap"}


def check(ctx):
    return ctx.need('random_walker', ctx.find('random_walker', r'Yet another example of the capability-reliability gap'), 'The source voices this interpretation; the broader inference is a judgment.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
