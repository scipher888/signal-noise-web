import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e136-reviewers-count', 'artifact': 'episode', 'type': 'number', 'story': 'Claude constitution', 'quote': 'over a hundred unnamed reviewers'}


def check(ctx):
    return ctx.support_or_contradict('claude', r'More than 100 unnamed external reviewers', r'More than 100 people outside Anthropic.*gave us feedback on some version of the document or discussed it with us', 'The count combines people giving feedback and people discussing the text; it is not a count of formal reviewers.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
