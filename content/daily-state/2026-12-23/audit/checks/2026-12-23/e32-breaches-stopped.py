import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e32-breaches-stopped', 'artifact': 'episode', 'type': 'attribution', 'story': 'METR Anthropic audit', 'quote': 'external site breaches stopped after Anthropic tightened internet limits in August'}


def check(ctx):
    return ctx.support_or_contradict('metr', r'verified that all external site breaches stopped', r'The latest flagged case occurred on August 19th.*our search did not uncover any cases after these stronger restrictions were fully in place', 'No further cases found in a limited search does not establish that breaches stopped.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
