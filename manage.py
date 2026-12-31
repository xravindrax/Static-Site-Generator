#!/usr/bin/env python
"""Django's command-line utility for administrative tasks."""
import os
import sys

# Polyfill for cgi module removed in 3.13+
import types
if 'cgi' not in sys.modules:
    sys.modules['cgi'] = types.ModuleType('cgi')
    # A basic mock for FieldStorage which is what Django uses
    class FieldStorage:
        def __init__(self, *args, **kwargs): pass
    sys.modules['cgi'].FieldStorage = FieldStorage


def main():
    """Run administrative tasks."""
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'staticsite.settings')
    try:
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        raise ImportError(
            "Couldn't import Django. Are you sure it's installed and "
            "available on your PYTHONPATH environment variable? Did you "
            "forget to activate a virtual environment?"
        ) from exc
    execute_from_command_line(sys.argv)


if __name__ == '__main__':
    main()
