import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'ot3-automated-quality', 'artifact': 'takeaways', 'type': 'objection', 'story': 'Claude Code trial', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'paper quality and effort scores rely on an automated Claude Opus 5\.5 grader')
    if not ctx.art_has(r'(?i)automated quality ratings|automated (?:Claude Opus (?:5\.5|five point five)|LLM|AI) grad(?:er|ing)|(?:quality|drafts|papers).{0,50}(?:rated|graded|scored) by Claude Opus (?:5\.5|five point five)'):
        return ctx.fail('framing', q, 'Qualify the reported quality comparison as automated grading.')
    return ctx.ok('framing', q)


if __name__ == '__main__':
    run_cli(CLAIM, check)
