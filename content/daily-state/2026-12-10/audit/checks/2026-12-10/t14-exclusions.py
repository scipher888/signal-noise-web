import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't14-exclusions', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'Mollick commentary', 'quote': "OpenAI's headline figures still exclude pretraining, API traffic, hardware manufacturing, and local community impacts"}


def check(ctx):
    q = ctx.find('openai', r'The headline numbers don.t include training \(for one recent flagship model, pretraining.*?\), API traffic, building data centers, or manufacturing chips')
    local = ctx.find('openai', r'This study doesn.t show our total footprint, or how any particular data center affects a community.s water supply or grid')
    if q and local:
        return ctx.fail('openai', q, 'The source specifically excludes chip manufacturing; hardware manufacturing is broader. The local-impact limitation is supported: ' + local)
    return ctx.need('openai', q or local, 'Could not establish the full exclusions list.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
