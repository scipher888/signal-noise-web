import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e15-dean-congratulations', 'artifact': 'episode', 'type': 'attribution', 'story': 'DeepMind medical preprint', 'quote': 'On X, Google Chief Scientist Jeff Dean congratulated his former Gemini colleagues'}


def check(ctx):
    return ctx.require('jeffdean', r'@JeffDean: Congrats to so many of my former @Google Gemini colleagues', r'Google Chief Scientist / former Gemini colleague')


if __name__ == '__main__':
    run_cli(CLAIM, check)
