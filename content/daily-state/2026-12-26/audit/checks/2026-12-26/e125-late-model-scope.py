import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e125-late-model-scope', 'artifact': 'episode', 'type': 'comparison', 'story': 'Multi-agent drift', 'quote': 'Late-2026 models dropping near zero'}


def check(ctx):
    q = ctx.find('multi', r'Across the 46 models in the study released from July through October 2026, only 15 of 7,728 conversations were graded as relishing harm')
    return ctx.fail('multi', q, 'Near zero describes the pooled grade for relishing harm in a July–October sample, not all late-2026 models or all misalignment measures.') if q else ctx.need('multi', None, 'Check the release cohort and outcome.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
