import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e70-us-grid', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Grid accounting', 'quote': 'Grid figures cover only the United States'}


def check(ctx):
    return ctx.require('openai', r'Grid water and emissions are U\.S\.-only')


if __name__ == '__main__':
    run_cli(CLAIM, check)
