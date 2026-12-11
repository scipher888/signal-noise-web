import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e65-half-time', 'artifact': 'episode', 'type': 'comparison', 'story': 'OpenAI cryo-EM benchmark', 'quote': 'Astra even finished map reconstruction in half the time'}


def check(ctx):
    q = ctx.find('openai', r'On map reconstruction, Astra took about half as long on average when it had no access to specialized tools')
    if q:
        return ctx.fail('openai', q, 'The reported ratio is approximate, averaged across runs and relative to runs with specialized tools, not a universal or human-relative result.')
    return ctx.need('openai', None, 'Check the comparator and averaging.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
