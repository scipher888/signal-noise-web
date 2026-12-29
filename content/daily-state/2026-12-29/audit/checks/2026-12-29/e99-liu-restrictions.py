import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e99-liu-restrictions', 'artifact': 'episode', 'type': 'attribution', 'story': 'Open versus closed', 'quote': "criticized Anthropic's restrictions"}


def check(ctx):
    return ctx.require('snowden2', r'Anthropic has extended its knowledge embargo from China to the whole of humanity', note='This is Liu’s criticism in Gao’s translated essay.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
