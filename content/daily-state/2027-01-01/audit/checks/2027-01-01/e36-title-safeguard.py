import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e36-title-safeguard', 'artifact': 'episode', 'type': 'comparison', 'story': 'Anthropic privacy', 'quote': 'a December thirtieth title safeguard not clearly present in September'}


def check(ctx):
    return ctx.require('spacexsi2', r'inspecting Dec 30 Claude Desktop code revealed a titleCarriesUserContent safeguard not clearly present during Bellamy.s Sept 11 beacon')


if __name__ == '__main__':
    run_cli(CLAIM, check)
