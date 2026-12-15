import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e41-weather-headlines', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Silent Earth', 'quote': 'asking for Kyiv weather and headlines'}


def check(ctx):
    return ctx.require('silent', r'grab today.s headlines and weather', r'laptop sat in a Kyiv basement shelter')


if __name__ == '__main__':
    run_cli(CLAIM, check)
