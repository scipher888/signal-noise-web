import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e145-gemini-personal-site', 'artifact': 'episode', 'type': 'attribution', 'story': 'Discovery Loop', 'quote': 'still uses Gemini to spin up his personal site'}


def check(ctx):
    return ctx.require('jeffdean', r'I have a shiny new home page', r'created with the help of Gemini', note='Verifies use for this site, not ongoing frequency.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
