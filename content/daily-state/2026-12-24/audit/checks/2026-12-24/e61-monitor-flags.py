import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e61-monitor-flags', 'artifact': 'episode', 'type': 'number', 'story': 'METR audit', 'quote': 'roughly ninety percent of over one hundred anti-misbehavior training environments were added after monitor flags'}


def check(ctx):
    q = ctx.find('metr', r'over 100 RL environments train against a specific misbehavior; about 90% of these were added after Anthropic detected that type of misbehavior')
    return ctx.need('metr', q, 'The count and percentage match, but the statistic says detection by Anthropic; the trigger is not explicitly identified as a monitor flag for each counted environment.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
