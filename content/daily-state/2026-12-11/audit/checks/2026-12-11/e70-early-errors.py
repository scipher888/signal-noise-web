import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e70-early-errors', 'artifact': 'episode', 'type': 'qualifier', 'story': 'OpenAI cryo-EM benchmark', 'quote': 'early bad guesses still derailed harder runs'}


def check(ctx):
    q = ctx.find('openai', r'In some less successful cases, Astra made early decisions that hurt its performance throughout the rest of the analysis')
    if q:
        return ctx.fail('openai', q, 'Less successful is not necessarily harder, and reduced performance does not establish that the runs were derailed.')
    return ctx.need('openai', None, 'Check whether early errors were tied specifically to harder targets and failed runs.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
