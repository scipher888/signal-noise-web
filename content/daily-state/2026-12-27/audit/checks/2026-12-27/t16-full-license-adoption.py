import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't16-full-license-adoption', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'RefineICL-2 licensing', 'quote': "Ant Group's inclusionAI became the first major firm to adopt the MIT plus No Claude license for its open tabular model RefineICL-2"}


def check(ctx):
    return ctx.require('ant', r'Ant Group.s frontier AI team, inclusionAI, has adopted the MITNC license', r'first time a major firm has picked the MITNC license for an open-source launch', r'RefineICL-2, is an open-source base model built for tabular data')


if __name__ == '__main__':
    run_cli(CLAIM, check)
