import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e03-open-launch', 'artifact': 'episode', 'type': 'attribution', 'story': 'Mistral Discovery', 'quote': 'Mistral launching an open-science team against closed-lab gatekeeping'}


def check(ctx):
    return ctx.require('mistralai', r'A handful of AI companies decide which scientists get frontier AI', r'Introducing Mistral Discovery, our new research team.*in the open')


if __name__ == '__main__':
    run_cli(CLAIM, check)
