import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'tc02-citation', 'artifact': 'takeaways', 'type': 'citation', 'story': 'takeaway 2', 'quote': None}
URL = 'https://github.com/0xburn/post-quantum-pqc-audit-skill'
ALLOWED = ['https://cfl.re/49fhK3H', 'https://github.com/0xburn/post-quantum-pqc-audit-skill', 'https://openai.com/index/joint-statement-post-quantum-cryptography/', 'https://www.anthropic.com/news/joint-statement-post-quantum-cryptography', 'https://x.com/AnthropicAI/status/2128328091781226844', 'https://x.com/OpenAI/status/2128337212819357795', 'https://x.com/Voxyz_ai/status/2128375843487408461', 'https://x.com/binji_x/status/2128367021201240171', 'https://x.com/dwarkesh_sp/status/2128373194025537685', 'https://x.com/emollick/status/2128365233479573748', 'https://x.com/emollick/status/2128372737324249281', 'https://x.com/peteyburn/status/2128379727371276513']


def check(ctx):
    if URL and URL in ALLOWED:
        return ctx.ok(None, None, 'Takeaway 2 cites ' + URL + ', which is listed in the episode sources.json.')
    return ctx.fail(None, None, 'Takeaway 2 cites %s, which is not in the episode sources.json.' % (URL or 'no URL'))


if __name__ == '__main__':
    run_cli(CLAIM, check)
