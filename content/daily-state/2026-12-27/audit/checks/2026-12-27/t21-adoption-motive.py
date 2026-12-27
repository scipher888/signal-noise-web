import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't21-adoption-motive', 'artifact': 'takeaways', 'type': 'opinion', 'story': 'RefineICL-2 licensing', 'quote': "pushing back against Anthropic's December 18 ban on external model-training research with Claude Opus"}


def check(ctx):
    return ctx.need('ant', ctx.find('ant', r'In response, developers crafted the MITNC license to push back against that divide'), 'The report attributes a motive to the license’s creators; verify whether it also establishes inclusionAI’s own motive.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
