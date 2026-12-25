import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e155-commit-summary', 'artifact': 'episode', 'type': 'attribution', 'story': 'Anthropic notes', 'quote': 'claiming decades-old conjectures in a single commit signed only by a model with issues and pull requests closed'}


def check(ctx):
    q = ctx.find('anthropic', r'every one of them marked "By Claude" with no human author on the commit')
    return ctx.need('anthropic', q, 'Displayed authorship does not establish a model-only commit signature; the other pieces are separately checkable.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
