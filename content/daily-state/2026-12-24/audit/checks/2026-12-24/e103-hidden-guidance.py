import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e103-hidden-guidance', 'artifact': 'episode', 'type': 'qualifier', 'story': 'GPT-Ada showcase', 'quote': 'until independent teams can test GPT-Ada outside an invite-only showcase, nobody can tell how much hidden human guidance sat behind those five polished studies'}


def check(ctx):
    return ctx.need('openai', ctx.find('openai', r'What you are about to see was created by humans using one of our Voyager models'), 'Human participation is disclosed; its extent and the claim that nobody can determine it are not established.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
