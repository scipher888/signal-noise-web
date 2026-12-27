import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't14-security-news-attribution', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'RefineICL-2 licensing', 'quote': 'Daily CyberSecurity reported'}


def check(ctx):
    return ctx.require('ant', r'Founder and Editor of Daily CyberSecurity', r'Ant Group.s frontier AI team, inclusionAI, has adopted the MITNC license')


if __name__ == '__main__':
    run_cli(CLAIM, check)
