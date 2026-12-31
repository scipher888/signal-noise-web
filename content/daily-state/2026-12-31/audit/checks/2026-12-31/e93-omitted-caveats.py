import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e93-omitted-caveats', 'artifact': 'episode', 'type': 'comparison', 'story': 'Ramp audit', 'quote': "Ramp's report includes caveats omitted on X"}


def check(ctx):
    q = ctx.find('ramp', r'This setup comes with additional costs and technical overhead and may not work for everyone')
    if q and ctx.find('polymarketmoney', r'omits Ramp\x27s caveats about U\.S\.-hosted deployment overhead') and ctx.absent('polymarketmoney', r'^(?!AFFILIATION NOTE).*?(?:technical overhead|additional costs|with limitations on the tools)'):
        return ctx.ok('ramp', q, 'Deployment overhead is in the report, not in the cited X post.')
    return ctx.need('ramp', q, 'Could not establish the omission for the cited post.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
