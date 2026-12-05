import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e34-untapped-web-value', 'artifact': 'episode', 'type': 'opinion', 'story': 'Atlantic-CC', 'quote': 'much value sits untapped in raw web text'}


def check(ctx):
    return ctx.need('michaelryan207', ctx.find('michaelryan207', r'much more data, at much higher quality'), 'Broad editorial extrapolation from the dataset release.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
