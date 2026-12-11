import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't20-error-complexity-link', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'OpenAI CryoAnalysisBench', 'quote': 'where early errors did not derail the run'}


def check(ctx):
    q = ctx.find('openai', r'In some less successful cases, Astra made early decisions that hurt its performance throughout the rest of the analysis')
    if q:
        return ctx.fail('openai', q, 'The source reports early mistakes in some less successful runs, not that simpler runs avoided derailment or that this explains their performance.')
    return ctx.need('openai', None, 'Check whether the report links error effects to target complexity.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
