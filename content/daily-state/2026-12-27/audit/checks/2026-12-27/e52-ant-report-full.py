import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e52-ant-report-full', 'artifact': 'episode', 'type': 'attribution', 'story': 'No Claude license', 'quote': "Daily CyberSecurity reported Ant Group's inclusionAI team became the first major firm to adopt the MIT plus No Claude license, MITNC, for its open tabular model RefineICL-2"}


def check(ctx):
    return ctx.require('ant', r'Founder and Editor of Daily CyberSecurity', r'Ant Group.s frontier AI team, inclusionAI, has adopted the MITNC license', r'first time a major firm has picked the MITNC license for an open-source launch', r'RefineICL-2, is an open-source base model built for tabular data')


if __name__ == '__main__':
    run_cli(CLAIM, check)
