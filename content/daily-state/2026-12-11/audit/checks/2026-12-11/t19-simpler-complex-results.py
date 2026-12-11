import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't19-simpler-complex-results', 'artifact': 'takeaways', 'type': 'comparison', 'story': 'OpenAI CryoAnalysisBench', 'quote': 'results clustered on simpler complexes'}


def check(ctx):
    q = ctx.find('openai', r'Astra has mainly shown expert-level performance on easier complexes')
    return ctx.need('openai', q, 'The source qualifies expert-level performance, not the distribution of all results. Check what results denotes in context.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
