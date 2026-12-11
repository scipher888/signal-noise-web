import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e56-raw-movies-scope', 'artifact': 'episode', 'type': 'qualifier', 'story': 'OpenAI cryo-EM benchmark', 'quote': 'built from raw cryo-electron microscope movies'}


def check(ctx):
    q = ctx.find('openai', r'30 test model building from a density map, 10 cover the full workflow from raw movies to an atomic model')
    if q:
        return ctx.fail('openai', q, 'Not all benchmark tasks start from raw movies; some start from supplied maps.')
    return ctx.need('openai', None, 'Check the benchmark input types.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
