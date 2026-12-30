import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e96-homepage-likes-launch', 'artifact': 'episode', 'type': 'attribution', 'story': 'Discovery Loop', 'quote': "Jeff Dean drew over forty-three hundred likes on X by unveiling a personal homepage built with Gemini using former colleague Jon Barron's template"}


def check(ctx):
    q = ctx.find('jeffdean', r'\b[\d,]+\s+Likes\b')
    m = re.search(r'([\d,]+)\s+Likes\b', q or '', re.I)
    if not m:
        return ctx.need('jeffdean', ctx.find('jeffdean', r'I have a shiny new home page'), 'No exact like count in the snapshot.')
    if int(m[1].replace(',', '')) <= 4300:
        return ctx.fail('jeffdean', q, 'Count does not exceed 4,300.')
    return ctx.require('jeffdean', re.escape(q), r'I have a shiny new home page', r'created with the help of Gemini', r'adopted the template of my former colleague @jon_barron')


if __name__ == '__main__':
    run_cli(CLAIM, check)
