import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e21-automated-grader', 'artifact': 'episode', 'type': 'comparison', 'story': 'MIT–Anthropic trial', 'quote': 'an automated Claude Opus 5.5 grader scored their drafts no higher on quality or effort'}


def check(ctx):
    return ctx.require('anthropic', r'An automated grader \(Claude Opus 5\.5\) assessed both the quality of papers and the effort they would have taken without an LLM', r'Treated participants, in contrast, produced papers that scored no better or worse than the control group.s')


if __name__ == '__main__':
    run_cli(CLAIM, check)
