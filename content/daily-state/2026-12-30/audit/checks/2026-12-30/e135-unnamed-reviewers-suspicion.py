import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e135-unnamed-reviewers-suspicion', 'artifact': 'episode', 'type': 'opinion', 'story': 'Claude constitution', 'quote': 'crediting over a hundred unnamed reviewers invites suspicion when an extreme line disappears'}


def check(ctx):
    return ctx.need('claude', ctx.find('claude', r'More than 100 people outside Anthropic.*gave us feedback'), 'Whether this invites suspicion and whether the line was extreme are editorial judgments.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
