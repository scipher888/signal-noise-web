import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e08-dual-mandate', 'artifact': 'episode', 'type': 'number', 'story': 'Federal AI agency', 'quote': "a dual mandate: preventing catastrophic harm while ensuring abundant access to AI's benefits"}


def check(ctx):
    return ctx.require('sama', r'dual mandate: protecting people from the serious harms AI could cause and ensuring that people everywhere have abundant access to the technology and its benefits', r'only on systems reasonably capable of causing catastrophic harm')


if __name__ == '__main__':
    run_cli(CLAIM, check)
