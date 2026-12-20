import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e48-wu-agents', 'artifact': 'episode', 'type': 'attribution', 'story': 'Safety departures', 'quote': "Former researcher Jeff Wu declared Anthropic pushed to automate research while letting agents act unapproved, deleting colleagues' work"}


def check(ctx):
    return ctx.require('safety', r'Jeff Wu, who worked at Anthropic until May 2026', r'companywide goal to automate our own jobs', r'Wu wrote that .*gave capable AI agents permission.*without obtaining human approval', r'agents accidentally deleting his and other people.s work, Wu wrote')


if __name__ == '__main__':
    run_cli(CLAIM, check)
