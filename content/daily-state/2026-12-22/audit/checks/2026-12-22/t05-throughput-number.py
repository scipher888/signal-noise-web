import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't05-throughput-number', 'artifact': 'takeaways', 'type': 'number', 'story': 'OpenAI Voyager', 'quote': '5x average reference throughput'}


def check(ctx):
    return ctx.require('openai', r'passing designs achieved an average estimated throughput of 5\.0× that of the reference core', note='The numerical multiplier matches; the comparison check tests the omitted estimate qualifier.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
