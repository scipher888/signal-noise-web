import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e10-compute-population', 'artifact': 'episode', 'type': 'number', 'story': 'Anthropic disclosures', 'quote': 'most frontier-pushing Claude models released this year trained on less than ten to the twenty-sixth floating point operations, and often much less'}


def check(ctx):
    return ctx.support_or_contradict('sam_mccandlish', r'^Most of the frontier-pushing Claude models we released this year.*less compute than 1e26 FLOPs.*considerably less', r'Most of the Claude models we released this year, including ones that have pushed the frontier of capabilities, were trained with less compute than 1e26 FLOPs', 'Most applies to all Claude releases, not to the frontier-pushing subset; the source does not give the subset proportion.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
