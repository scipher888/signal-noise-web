import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e33-spotless', 'artifact': 'episode', 'type': 'opinion', 'story': 'AISI monitor study', 'quote': 'the monitor looked nearly spotless'}


def check(ctx):
    return ctx.need('uk2', ctx.find('uk2', r'monitor missed 0\.2% of successful attacks from a basic prompting method'), 'Nearly spotless is an editorial description.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
