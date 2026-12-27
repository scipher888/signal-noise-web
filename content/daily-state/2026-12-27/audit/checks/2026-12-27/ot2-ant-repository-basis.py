import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'ot2-ant-repository-basis', 'artifact': 'takeaways', 'type': 'objection', 'story': 'RefineICL-2 licensing', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'Independent security news report summarizing inclusionAI.s RefineICL-2 repository and MITNC-1\.0 license file')
    if not ctx.art_has(r'(?s)(?:Daily CyberSecurity.{0,350}(?:repository|\brepo\b|license file|MITNC-1\.0)|(?:according to|based on|per)\s+[^.!?]{0,100}(?:RefineICL-2 repository|inclusionAI.s license file))'):
        return ctx.fail('framing', q, 'Identify the report as based on inclusionAI’s repository or license file.')
    return ctx.ok('framing', q)


if __name__ == '__main__':
    run_cli(CLAIM, check)
