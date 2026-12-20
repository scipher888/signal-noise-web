import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e58-process-comparison', 'artifact': 'episode', 'type': 'comparison', 'story': 'Safety departures', 'quote': 'improved incident processes'}


def check(ctx):
    return ctx.require('safety', r'he noted OpenAI has improved processes to respond to AI safety incidents since then')


if __name__ == '__main__':
    run_cli(CLAIM, check)
