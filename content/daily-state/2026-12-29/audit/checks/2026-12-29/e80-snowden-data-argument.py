import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e80-snowden-data-argument', 'artifact': 'episode', 'type': 'attribution', 'story': 'Open versus closed', 'quote': 'arguing hidden reasoning and data harvesting build a hostile world'}


def check(ctx):
    return ctx.require('ezradulis', r'not allowing you to see how this model is thinking', r'you.re giving them data that they are using to create a world that is openly hostile to you', note='Supports Snowden’s argument, not an independent finding about data use.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
