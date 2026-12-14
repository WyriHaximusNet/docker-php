import re
import pytest


def is_php_86_plus(host):
    """Check if PHP version is 8.6 or higher."""
    version = host.run('php -r "echo PHP_VERSION;"').stdout.strip()
    major_minor = version.split('.')[0:2]
    return float('.'.join(major_minor)) >= 8.6


def skip_if_php_86_plus(host, reason):
    if is_php_86_plus(host):
        version = host.run('php -r "echo PHP_VERSION;"').stdout.strip()
        pytest.skip(reason + ' on PHP ' + version)
    return False


def is_php_pre_release(host):
    """Match Dockerfile pre-release gates (alpha/beta/RC), not a fixed minor version.

    Only look at PHP's own version, `php -v` also lists pre-release extensions such as Xdebug.
    """
    version = host.run('php -r "echo PHP_VERSION;"').stdout.strip().lower()
    return 'alpha' in version or 'beta' in version or 'rc' in version


def skip_if_php_pre_release(host, reason):
    if is_php_pre_release(host):
        version = host.run('php -r "echo PHP_VERSION;"').stdout.strip()
        pytest.skip(reason + ' on PHP ' + version)
