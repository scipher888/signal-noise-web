import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e98-gemini-template', 'artifact': 'episode', 'type': 'attribution', 'story': 'Discovery Loop', 'quote': "a personal homepage built with Gemini using former colleague Jon Barron's template"}


def check(ctx):
    return ctx.require('jeffdean', r'I have a shiny new home page', r'created with the help of Gemini', r'adopted the template of my former colleague @jon_barron')


if __name__ == '__main__':
    run_cli(CLAIM, check)
