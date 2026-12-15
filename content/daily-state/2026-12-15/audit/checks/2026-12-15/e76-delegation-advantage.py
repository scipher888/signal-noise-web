import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e76-delegation-advantage', 'artifact': 'episode', 'type': 'comparison', 'story': 'Human Understanding', 'quote': 'delegating decisions confers competitive advantage'}


def check(ctx):
    return ctx.require('openai22', r'As models become more capable, individuals and organizations who entrust them with increasingly consequential decisions will gain a competitive advantage', note='The source frames this as a prediction as capabilities increase.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
