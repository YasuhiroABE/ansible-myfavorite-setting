# -*- coding: utf-8 -*-
# Filters to convert apt repository definitions for the deb822_repository module.

from __future__ import absolute_import, division, print_function
__metaclass__ = type

import re

from ansible.errors import AnsibleFilterError
from ansible.module_utils.common.collections import is_string
from ansible.module_utils.common.text.converters import to_text

# e.g. "deb [arch=amd64 signed-by=/etc/apt/keyrings/foo.gpg] https://example.com/ubuntu noble main"
ONE_LINE_RE = re.compile(
    r'^\s*(?P<type>deb|deb-src)\s+'
    r'(?:\[(?P<options>[^\]]*)\]\s+)?'
    r'(?P<uri>\S+)\s+(?P<suite>\S+)'
    r'(?P<components>(?:\s+\S+)*)\s*$'
)

# one-line option name -> (deb822_repository parameter, is_list)
ONE_LINE_OPTIONS = {
    'arch': ('architectures', True),
    'lang': ('languages', True),
    'target': ('targets', True),
    'signed-by': ('signed_by', False),
    'trusted': ('trusted', False),
}


def _repo_name(uri, suite):
    # Only [a-z0-9-] so that every ansible-core version derives the same .sources file name.
    uri = re.sub(r'^[a-z][a-z0-9+.-]*://', '', uri.lower())
    return re.sub(r'[^a-z0-9]+', '-', '%s %s' % (uri, suite.lower())).strip('-')


def _parse_one_line(line):
    m = ONE_LINE_RE.match(line)
    if m is None:
        raise AnsibleFilterError(
            "unsupported apt repository definition %r: use the one-line format "
            "'deb [options] URI SUITE [COMPONENT...]' or a dict of deb822_repository parameters" % line)

    repo = {
        'name': _repo_name(m.group('uri'), m.group('suite')),
        'types': [m.group('type')],
        'uris': [m.group('uri')],
        'suites': [m.group('suite')],
    }
    components = m.group('components').split()
    if components:
        repo['components'] = components

    for option in (m.group('options') or '').split():
        key, sep, value = option.partition('=')
        if not sep or key not in ONE_LINE_OPTIONS:
            raise AnsibleFilterError("unsupported option %r in apt repository definition %r" % (option, line))
        param, is_list = ONE_LINE_OPTIONS[key]
        if is_list:
            repo[param] = value.split(',')
        elif param == 'trusted':
            repo[param] = value.lower() in ('yes', 'true', '1')
        else:
            repo[param] = value
    return repo


def mfts_deb822_repos(repos):
    """Normalize a list of apt repositories into deb822_repository parameter dicts.

    Each item is either a dict of deb822_repository parameters (``name`` is required)
    or a legacy one-line string as accepted by the apt_repository module.
    """
    result = []
    for repo in repos or []:
        if isinstance(repo, dict):
            if not repo.get('name'):
                raise AnsibleFilterError("apt repository definition %r requires the 'name' key" % (repo,))
            result.append(dict(repo))
        elif is_string(repo):
            result.append(_parse_one_line(to_text(repo)))
        else:
            raise AnsibleFilterError("unsupported apt repository definition %r" % (repo,))
    return result


def mfts_one_line_regex(line):
    """Return a regexp matching the given one-line repository entry, ignoring extra whitespace."""
    return r'^\s*' + r'\s+'.join(re.escape(token) for token in to_text(line).split()) + r'\s*$'


class FilterModule(object):

    def filters(self):
        return {
            'mfts_deb822_repos': mfts_deb822_repos,
            'mfts_one_line_regex': mfts_one_line_regex,
        }
